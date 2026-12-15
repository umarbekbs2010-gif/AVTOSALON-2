from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    UpdateAPIView,
    DestroyAPIView,
    RetrieveAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

from .models import Avtosalon, Transport
from .serializers import AvtosalonSerializer, TransportSerializer




class AvtosalonDetailAPIView(RetrieveAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer



class AvtosalonListCreateAPIView(ListCreateAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer



class AvtosalonMixedAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer



class TransportDetailAPIView(RetrieveAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer



class TransportListCreateAPIView(ListCreateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer



class TransportMixedAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer