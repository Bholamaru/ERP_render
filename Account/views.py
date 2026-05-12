from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime



from Sales.models import Invoice
from Sales.serializers import InvoiceSerializer
class InvoiceDateFilterAPIView(APIView):
    def get(self, request):
        from_date = request.GET.get('from_date')
        to_date = request.GET.get('to_date')

        if not from_date or not to_date:
            return Response(
                {
                    "status": False,
                    "message": "from_date and to_date are required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            from_date = datetime.strptime(from_date, "%Y-%m-%d").date()
            to_date = datetime.strptime(to_date, "%Y-%m-%d").date()
        except ValueError:
            return Response(
                {
                    "status": False,
                    "message": "Date format should be YYYY-MM-DD"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        invoices = Invoice.objects.filter(
            invoice_Date__range=[from_date, to_date]
        ).order_by('-invoice_Date')

        serializer = InvoiceSerializer(invoices, many=True)

        return Response(
            {
                "status": True,
                "count": invoices.count(),
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )