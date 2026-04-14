from django.urls import path
from .views import *

urlpatterns = [
     path('assessable-report/', AssessableValueReport.as_view(), name='assessable-report'),
     path('monthly/report/',AssessableMonthlyReport.as_view() , name='Tax-invocice-monthly-report'),
    
]