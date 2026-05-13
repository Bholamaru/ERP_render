from rest_framework import serializers
from .models import *



class PendingBillGrnlistSerializer(serializers.ModelSerializer):
    class Meta:
        model = PendingBillGrnlist
        fields = '__all__'