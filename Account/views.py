from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime

from .models import *
from .serializers import *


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

from datetime import datetime
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from Purchase.models import PurchasePO
from Purchase.serializers import PurchasePOSerializer


# class PurchasePODateFilterAPIView(APIView):

#     def get(self, request):
#         from_date = request.GET.get('from_date')
#         to_date = request.GET.get('to_date')

#         queryset = PurchasePO.objects.all().order_by('-id')

#         # Filter by PoDate range
#         if from_date and to_date:
#             try:
#                 from_date = datetime.strptime(from_date, "%Y-%m-%d").date()
#                 to_date = datetime.strptime(to_date, "%Y-%m-%d").date()

#                 queryset = queryset.filter(
#                     PoDate__range=[from_date, to_date]
#                 )

#             except ValueError:
#                 return Response(
#                     {
#                         "message": "Invalid date format. Use YYYY-MM-DD"
#                     },
#                     status=status.HTTP_400_BAD_REQUEST
#                 )

#         serializer = PurchasePOSerializer(queryset, many=True)

#         return Response(
#             {
#                 "message": "Data fetched successfully",
#                 "count": queryset.count(),
#                 "data": serializer.data
#             },
#             status=status.HTTP_200_OK
#         )
 

class PurchasePODateFilterAPIView(APIView):

    def get(self, request):

        from_date = request.GET.get('from_date')
        to_date = request.GET.get('to_date')

        queryset = PurchasePO.objects.all().order_by('-id')

        # ✅ Date Filter
        if from_date and to_date:
            try:
                from_date = datetime.strptime(
                    from_date,
                    "%Y-%m-%d"
                ).date()

                to_date = datetime.strptime(
                    to_date,
                    "%Y-%m-%d"
                ).date()

                queryset = queryset.filter(
                    PoDate__range=[from_date, to_date]
                )

            except ValueError:
                return Response(
                    {
                        "message": "Invalid date format. Use YYYY-MM-DD"
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

        # ✅ Existing Bill Register PO + ItemCode
        existing_pairs = set(
            BillRegisterItem.objects.values_list(
                'po_no',
                'item_code'
            )
        )

        final_data = []

        for po in queryset:

            # ✅ Correct ManyToMany field
            po_items = po.Item_Detail_Enter.all()

            filtered_items = []

            for item in po_items:

                pair = (po.PoNo, item.Item)

                # ✅ Agar bill register me nahi hai
                if pair not in existing_pairs:

                    filtered_items.append({
                        "id": item.id,
                        "Item": item.Item,
                        "ItemDescription": item.ItemDescription,
                        "ItemSize": item.ItemSize,
                        "Rate": item.Rate,
                        "Disc": item.Disc,
                        "Qty": item.Qty,
                        "Unit": item.Unit,
                        "Particular": item.Particular,
                        "Mill_Name": item.Mill_Name,
                        "DeliveryDt": item.DeliveryDt,
                    })

            # ✅ Agar items bache hain tabhi PO show karo
            if filtered_items:

                po_data = PurchasePOSerializer(po).data

                # overwrite item details
                po_data["item_details"] = filtered_items

                final_data.append(po_data)

        return Response(
            {
                "message": "Data fetched successfully",
                "count": len(final_data),
                "data": final_data
            },
            status=status.HTTP_200_OK
        )


class PendingBillGrnlistAPIView(APIView):
    # GET ALL DATA
    def get(self, request):
        queryset = PendingBillGrnlist.objects.all().order_by('-id')
        serializer = PendingBillGrnlistSerializer(queryset, many=True)

        return Response({
            "message": "Data fetched successfully",
            "count": queryset.count(),
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    # CREATE DATA
    def post(self, request):
        serializer = PendingBillGrnlistSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "Data created successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "message": "Validation error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    




class BillRegisterAPIView(APIView):
    
    def get(self, request, pk=None):

        # SINGLE
        if pk:
            try:
                obj = BillRegister.objects.get(id=pk)

            except BillRegister.DoesNotExist:
                return Response({
                    "message": "Data not found"
                }, status=status.HTTP_404_NOT_FOUND)

            serializer = BillRegisterSerializer(obj)

            return Response({
                "message": "Single data fetched successfully",
                "data": serializer.data
            })

        queryset = BillRegister.objects.all().order_by('-id')
        serializer = BillRegisterSerializer(queryset, many=True)

        return Response({
            "message": "Data fetched successfully",
            "count": queryset.count(),
            "data": serializer.data
        })

    # POST
    def post(self, request):
        serializer = BillRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "Data created successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    # PUT
    def put(self, request, pk):
        try:
            obj = BillRegister.objects.get(id=pk)

        except BillRegister.DoesNotExist:
            return Response({
                "message": "Data not found"
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = BillRegisterSerializer(
            obj,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "Data updated successfully",
                "data": serializer.data
            })

        return Response({
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    # DELETE
    def delete(self, request, pk):
        try:
            obj = BillRegister.objects.get(id=pk)

        except BillRegister.DoesNotExist:
            return Response({
                "message": "Data not found"
            }, status=status.HTTP_404_NOT_FOUND)

        obj.delete()

        return Response({
            "message": "Data deleted successfully"
        })
    


from .utils import create_bill_no
class GenerateBillNumberAPIView(APIView):
    def get(self, request):
        try:
            bill_no = create_bill_no()

            return Response({
                "message": "Bill number generated successfully",
                "bill_no": bill_no
            }, status=status.HTTP_200_OK)

        except ValueError as e:

            return Response({
                "error": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        


from Store.models import InwardChallan2
from Store.serializers import InwardChallanSerializer

class InwardChallanDateFilterAPIView(APIView):
    def get(self, request):
        from_date = request.GET.get('from_date')
        to_date = request.GET.get('to_date')
        supplier_name = request.GET.get('supplier_name')

        queryset = InwardChallan2.objects.all().order_by('-id')

        if supplier_name:
            queryset = queryset.filter(
                SupplierName__icontains=supplier_name
            )

        if from_date and to_date:
            try:
                from_date_obj = datetime.strptime(
                    from_date,
                    "%Y-%m-%d"
                ).date()

                to_date_obj = datetime.strptime(
                    to_date,
                    "%Y-%m-%d"
                ).date()

                # ⚠ InwardDate is CharField
                queryset = queryset.filter(
                    InwardDate__range=[
                        str(from_date_obj),
                        str(to_date_obj)
                    ]
                )

            except ValueError:

                return Response(
                    {
                        "message": "Invalid date format. Use YYYY-MM-DD"
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

        serializer = InwardChallanSerializer(
            queryset,
            many=True
        )

        return Response(
            {
                "message": "Data fetched successfully",
                "count": queryset.count(),
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )
    


class JobworkBillRegisterAPIView(APIView):
    def get(self, request, pk=None):
        try:
            if pk:
                obj = JobworkBillRegister.objects.get(id=pk)
                serializer = JobworkBillRegisterSerializer(obj)

                return Response({
                    "message": "Data fetched successfully",
                    "data": serializer.data
                }, status=status.HTTP_200_OK)

            queryset = JobworkBillRegister.objects.all().order_by('-id')
            serializer = JobworkBillRegisterSerializer(queryset, many=True)

            return Response({
                "message": "Data fetched successfully",
                "count": queryset.count(),
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        except JobworkBillRegister.DoesNotExist:
            return Response({
                "message": "Data not found"
            }, status=status.HTTP_404_NOT_FOUND)

    def post(self, request):
        serializer = JobworkBillRegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "Data created successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "message": "Validation error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        try:
            obj = JobworkBillRegister.objects.get(id=pk)

        except JobworkBillRegister.DoesNotExist:
            return Response({
                "message": "Data not found"
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = JobworkBillRegisterSerializer(
            obj,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "Data updated successfully",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        return Response({
            "message": "Validation error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            obj = JobworkBillRegister.objects.get(id=pk)

        except JobworkBillRegister.DoesNotExist:
            return Response({
                "message": "Data not found"
            }, status=status.HTTP_404_NOT_FOUND)

        obj.delete()

        return Response({
            "message": "Data deleted successfully"
        }, status=status.HTTP_200_OK)
    


from .utils import create_jobwork_bill_no
class GeneratejobworkBillNumberAPIView(APIView):
    def get(self, request):
        try:
            bill_no = create_jobwork_bill_no()

            return Response({
                "message": "Bill number generated successfully",
                "bill_no": bill_no
            }, status=status.HTTP_200_OK)

        except ValueError as e:

            return Response({
                "error": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        