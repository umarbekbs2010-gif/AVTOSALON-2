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


# ----------- Avtosalon -----------
# (Oldingi List, Create, Edit, Delete viewlaringiz shu yerda qoladi)

class AvtosalonDetailAPIView(RetrieveAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


# Mixed APIView (Ro'yxatni ko'rish + Yangi qo'shish)
class AvtosalonListCreateAPIView(ListCreateAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


# Mixed APIView (Bittasini ko'rish + Tahrirlash + O'chirish)
class AvtosalonMixedAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


# ----------- Transport -----------
# (Oldingi List, Create, Edit, Delete viewlaringiz shu yerda qoladi)

class TransportDetailAPIView(RetrieveAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


# Mixed APIView (Ro'yxatni ko'rish + Yangi qo'shish)
class TransportListCreateAPIView(ListCreateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


# Mixed APIView (Bittasini ko'rish + Tahrirlash + O'chirish)
class TransportMixedAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer