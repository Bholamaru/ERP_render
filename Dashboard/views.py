from django.shortcuts import render

# Create your views here.


from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from Sales.models import GstdetailsInvoice, SalesRateDiff
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from Sales.models import GstdetailsInvoice, SalesRateDiff

class AssessableValueReport(APIView):
    def get(self, request):
        month = request.query_params.get("month")
        year = request.query_params.get("year")

        # =========================
        # 🔹 Invoice Data
        # =========================
        invoice_data = GstdetailsInvoice.objects.select_related('invoice')

        if year:
            invoice_data = invoice_data.filter(invoice__invoice_Date__year=year)

        if month:
            invoice_data = invoice_data.filter(invoice__invoice_Date__month=month)

        gst_total = invoice_data.filter(
            invoice__items__invoice_type="GST"
        ).aggregate(total=Sum('assessble_value'))['total'] or 0

        scrap_total = invoice_data.filter(
            invoice__items__invoice_type="SCRAP"
        ).aggregate(total=Sum('assessble_value'))['total'] or 0

        # =========================
        # 🔹 Rate Diff Data
        # =========================
        rate_diff_data = SalesRateDiff.objects.all()

        if year:
            rate_diff_data = rate_diff_data.filter(debit_note_date__year=year)

        if month:
            rate_diff_data = rate_diff_data.filter(debit_note_date__month=month)

        rate_diff_total = rate_diff_data.aggregate(
            total=Sum('ass_amount')
        )['total'] or 0

        # =========================
        # 🔹 Grand Total
        # =========================
        grand_total = gst_total + scrap_total + rate_diff_total

        return Response({
            "month": month,
            "year": year,
            "GST_total_assessable_value": gst_total,
            "SCRAP_total_assessable_value": scrap_total,
            "RATE_DIFF_total_assessable_value": rate_diff_total,
            "GRAND_TOTAL": grand_total
        })
    

from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from django.db.models.functions import TruncDate
import calendar
from datetime import date

class AssessableMonthlyReport(APIView):
    def get(self, request):
        year = int(request.GET.get('year'))
        month = int(request.GET.get('month'))

        # ✅ No TruncDate (Fix crash)
        queryset = (
            GstdetailsInvoice.objects
            .filter(
                invoice__invoice_Date__isnull=False,
                invoice__invoice_Date__year=year,
                invoice__invoice_Date__month=month
            )
            .values('invoice__invoice_Date')   # 👈 direct use
            .annotate(total_assessable=Sum('assessble_value'))
            .order_by('invoice__invoice_Date')
        )

        # Convert to dict
        data_dict = {
            str(item['invoice__invoice_Date']): item['total_assessable']
            for item in queryset
        }

        # Full month data
        import calendar
        from datetime import date

        total_days = calendar.monthrange(year, month)[1]

        result = []
        for day in range(1, total_days + 1):
            d = date(year, month, day)
            result.append({
                "date": str(d),
                "total_assessable": data_dict.get(str(d), 0)
            })

        return Response(result)
    

from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum, IntegerField
from django.db.models.functions import Cast, Coalesce
from django.db.models import Value
from Sales.models import InvoiceItemdetails

class TopCustomersReport(APIView):
    def get(self, request):

        queryset = (
            InvoiceItemdetails.objects
            .values('customer')
            .annotate(
                total_po_qty=Coalesce(
                    Sum(Cast('po_qty', IntegerField())), Value(0)
                ),
                total_assessable=Coalesce(
                    Sum('invoice__GSTdetails__assessble_value'), Value(0)
                )
            )
            .order_by('-total_po_qty')[:5]
        )
        return Response(queryset)
    



from django.db.models import Sum, IntegerField
from django.db.models.functions import Cast
from rest_framework.views import APIView
from rest_framework.response import Response

class CustomerDescriptionSummary(APIView):
    def get(self, request):
        from_date = request.GET.get('from_date')
        to_date = request.GET.get('to_date')

        queryset = InvoiceItemdetails.objects.all()

        # ✅ Date filter
        if from_date and to_date:
            queryset = queryset.filter(date__range=[from_date, to_date])

        data = (
            queryset
            .values('customer', 'description')
            .annotate(
                total_po_qty=Sum(Cast('po_qty', IntegerField())),
                total_assessable_value=Sum('invoice__GSTdetails__assessble_value')
            )
        )

        return Response(data)