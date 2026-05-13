from rest_framework import serializers
from .models import *



class PendingBillGrnlistSerializer(serializers.ModelSerializer):
    class Meta:
        model = PendingBillGrnlist
        fields = '__all__'




class BillRegisterItemSerializer(serializers.ModelSerializer):

    class Meta:
        model = BillRegisterItem
        fields = '__all__'


class BillRegisterSerializer(serializers.ModelSerializer):
    items = BillRegisterItemSerializer(many=True)

    class Meta:
        model = BillRegister
        fields = '__all__'

    def create(self, validated_data):
            items_data = validated_data.pop('items', [])

            # Parent Save
            bill_register = BillRegister.objects.create(**validated_data)

            # Child Save
            for item in items_data:
                BillRegisterItem.objects.create(
                    bill_register=bill_register,
                    **item
                )

            return bill_register