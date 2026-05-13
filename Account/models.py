from django.db import models

# Create your models here.


class PendingBillGrnlist(models.Model):
    grn_no = models.CharField(max_length=200,blank=True,null=True)
    grn_date = models.DateField(blank=True,null=True)
    challan_no = models.CharField(max_length=200,blank=True,null=True)
    challan_date = models.DateField(blank=True,null=True)
    invoice_no = models.CharField(max_length=200,blank=True,null=True)
    invoice_date = models.DateField(blank=True,null=True)
    supplier_name = models.CharField(max_length=500,blank=True,null=True)
    po_no = models.CharField(max_length=200,blank=True,null=True)
    total = models.CharField(max_length=200,blank=True,null=True)
    user = models.CharField(max_length=200,blank=True,null=True)
    select = models.BooleanField(default=False,blank=True ,null=True)
    