from rest_framework import generics
from .models import DeliveryBoy, DeliveryAssignment
from .serializers import DeliveryBoySerializer, DeliveryAssignmentSerializer


# DELIVERY BOY

class DeliveryBoyCreateView(generics.CreateAPIView):

    queryset = DeliveryBoy.objects.all()
    serializer_class = DeliveryBoySerializer


class DeliveryBoyListView(generics.ListAPIView):

    queryset = DeliveryBoy.objects.all()
    serializer_class = DeliveryBoySerializer


class DeliveryBoyDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = DeliveryBoy.objects.all()
    serializer_class = DeliveryBoySerializer


# DELIVERY ASSIGNMENT

class DeliveryAssignView(generics.CreateAPIView):

    queryset = DeliveryAssignment.objects.all()
    serializer_class = DeliveryAssignmentSerializer


class DeliveryListView(generics.ListAPIView):

    queryset = DeliveryAssignment.objects.all()
    serializer_class = DeliveryAssignmentSerializer


class DeliveryStatusUpdateView(generics.UpdateAPIView):

    queryset = DeliveryAssignment.objects.all()
    serializer_class = DeliveryAssignmentSerializer