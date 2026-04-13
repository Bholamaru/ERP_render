from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from django.db.models.functions import ExtractMonth, ExtractYear
from Sales.models import GstdetailsInvoice



# class AssessableValueReport(APIView):
#     def get(self, request):
#         month = request.query_params.get("month")
#         year = request.query_params.get("year")

#         data = GstdetailsInvoice.objects.select_related('invoice')

#         # Filter by year
#         if year:
#             data = data.filter(invoice__invoice_Date__year=year)

#         # Filter by month
#         if month:
#             data = data.filter(invoice__invoice_Date__month=month)

#         # 🔹 GST total
#         gst_total = data.filter(
#             invoice__items__invoice_type="GST"
#         ).aggregate(total=Sum('assessble_value'))['total'] or 0

#         # 🔹 SCRAP total
#         scrap_total = data.filter(
#             invoice__items__invoice_type="SCRAP"
#         ).aggregate(total=Sum('assessble_value'))['total'] or 0

#         return Response({
#             "month": month,
#             "year": year,
#             "GST_total_assessable_value": gst_total,
#             "SCRAP_total_assessable_value": scrap_total
#         })
    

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