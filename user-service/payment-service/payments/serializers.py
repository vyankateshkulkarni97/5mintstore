from rest_framework import serializers
from .models import Payment, PaymentLog


class PaymentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Payment
        fields = '__all__'


class PaymentLogSerializer(serializers.ModelSerializer):

    class Meta:
        model = PaymentLog
        fields = '__all__'