from django.urls import path

from django.urls import path
from .views import *

urlpatterns = [
    path('production-schedule/', ProductionScheduleAPIView.as_view(),name='Production-schedule'),
    path('production-schedule/<int:pk>/', ProductionScheduleAPIView.as_view() , name='Production-schedule-delete'),
    path("schedule-month-filter/", ScheduleMonthFilterAPIView.as_view(), name='Schedule-month-wise-data'),
]