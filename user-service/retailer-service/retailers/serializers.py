from rest_framework import serializers
from .models import Retailer, StoreTiming


class StoreTimingSerializer(serializers.ModelSerializer):

    class Meta:
        model = StoreTiming
        fields = '__all__'


class RetailerSerializer(serializers.ModelSerializer):

    timings = StoreTimingSerializer(many=True, read_only=True)

    class Meta:
        model = Retailer
        fields = '__all__'