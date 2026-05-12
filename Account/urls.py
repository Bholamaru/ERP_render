from django.urls import path

from django.urls import path
from .views import *

urlpatterns = [
    path('invoice/date-filter/',InvoiceDateFilterAPIView.as_view(),name='Sales-GSTinvoice-date-filter'),
]