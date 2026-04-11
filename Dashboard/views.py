from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from django.db.models.functions import ExtractMonth, ExtractYear
from Sales.models import GstdetailsInvoice

class AssessableValueReport(APIView):
    def get(self, request):
        month = request.query_params.get("month")
        year = request.query_params.get("year")

        data = GstdetailsInvoice.objects.select_related('invoice')

        # Filter by year
        if year:
            data = data.filter(invoice__invoice_Date__year=year)

        # Filter by month (if provided)
        if month:
            data = data.filter(invoice__invoice_Date__month=month)

        total = data.aggregate(total_assessable=Sum('assessble_value'))

        return Response({
            "month": month,
            "year": year,
            "total_assessable_value": total['total_assessable'] or 0
        })