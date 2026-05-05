from django.db import models

# Create your models here.

from Settings.models import ScheduleMonthMaster
class ProductionSchedule(models.Model):
    schedule_month = models.ForeignKey(ScheduleMonthMaster,on_delete=models.CASCADE, related_name="production_schedules",blank=True,null=True            )
    rev_no = models.CharField(max_length=3000,blank=True,null=True)
    customer_name = models.CharField(max_length=3000,blank=True,null=True)
    so_no_date = models.DateField(blank=True,null=True)
    po_no_date = models.DateField(blank=True,null=True)
    schedule_no = models.CharField(max_length=3000,blank=True,null=True)
    item_no = models.CharField(max_length=3000,blank=True,null=True)
    item_code = models.CharField(max_length=3000,blank=True,null=True)
    item_description = models.CharField(max_length=3000,blank=True,null=True)
    sch_rec_on = models.DateField(blank=True,null=True)
    sch_qty = models.CharField(max_length=3000,blank=True,null=True)
    buffer_qty = models.CharField(max_length=3000,blank=True,null=True)
    next_month_sc =models.CharField(max_length=3000,blank=True,null=True)
    due_dispatch_date = models.DateField(blank=True,null=True)