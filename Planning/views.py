from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import *
from .serializers import *


class ProductionScheduleAPIView(APIView):

    # ✅ GET (All Data)
    def get(self, request):
        queryset = ProductionSchedule.objects.all().order_by('-id')
        serializer = ProductionScheduleSerializer(queryset, many=True)

        return Response({
            "message": "Data fetched successfully",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    

    def post(self, request):
        print("DATA AA RHA HAI:", request.data)   # 👈 check input

        serializer = ProductionScheduleSerializer(data=request.data)

        if serializer.is_valid():
            obj = serializer.save()

            print("SAVE HO GYA:", obj.id)   # 👈 check saved id

            return Response({
                "message": "Created successfully",
                "data": serializer.data
            }, status=201)

        print("ERROR AA RHA HAI:", serializer.errors)  # 👈 main debug
        return Response(serializer.errors, status=400)
    # ✅ POST (Create)
    # def post(self, request):
    #     serializer = ProductionScheduleSerializer(data=request.data)

    #     if serializer.is_valid():
    #         serializer.save()
    #         return Response({
    #             "message": "Created successfully",
    #             "data": serializer.data
    #         }, status=status.HTTP_201_CREATED)

    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    # ✅ PUT (Update by ID)
    def put(self, request, pk):
        obj = get_object_or_404(ProductionSchedule, pk=pk)

        serializer = ProductionScheduleSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Updated successfully",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    # ✅ DELETE (Delete by ID)
    def delete(self, request, pk):
        obj = get_object_or_404(ProductionSchedule, pk=pk)
        obj.delete()

        return Response({
            "message": "Deleted successfully"
        }, status=status.HTTP_200_OK)
    

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from Settings.models import ScheduleMonthMaster
from Settings.serializers import ScheduleMonthSerializer

class ScheduleMonthFilterAPIView(APIView):

    def get(self, request):
        month_name = request.query_params.get("month_name")   # e.g. MARCH 2026

        queryset = ScheduleMonthMaster.objects.all()

        if month_name:
            queryset = queryset.filter(month_name__iexact=month_name)

        serializer = ScheduleMonthSerializer(queryset, many=True)

        return Response({
            "message": "Filtered data fetched successfully",
            "data": serializer.data
        }, status=status.HTTP_200_OK)