from rest_framework import generics
from .models import Retailer, StoreTiming
from .serializers import RetailerSerializer, StoreTimingSerializer


# RETAILER

class RetailerCreateView(generics.CreateAPIView):

    queryset = Retailer.objects.all()
    serializer_class = RetailerSerializer


class RetailerListView(generics.ListAPIView):

    queryset = Retailer.objects.all()
    serializer_class = RetailerSerializer


class RetailerDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Retailer.objects.all()
    serializer_class = RetailerSerializer


# STORE TIMINGS

class StoreTimingCreateView(generics.CreateAPIView):

    queryset = StoreTiming.objects.all()
    serializer_class = StoreTimingSerializer


class StoreTimingListView(generics.ListAPIView):

    queryset = StoreTiming.objects.all()
    serializer_class = StoreTimingSerializer


class StoreTimingDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = StoreTiming.objects.all()
    serializer_class = StoreTimingSerializer