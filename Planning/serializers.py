from rest_framework import serializers
from .models import *




class ProductionScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductionSchedule
        fields = '__all__'