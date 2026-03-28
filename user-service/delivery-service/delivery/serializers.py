from rest_framework import serializers
from .models import DeliveryBoy, DeliveryAssignment


class DeliveryBoySerializer(serializers.ModelSerializer):

    class Meta:
        model = DeliveryBoy
        fields = '__all__'


class DeliveryAssignmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = DeliveryAssignment
        fields = '__all__'