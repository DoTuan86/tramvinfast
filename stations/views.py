from rest_framework import viewsets
from .models import Station
from .serializers import StationSerializer

class StationViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint cho phép xem danh sách các trạm sạc.
    """
    queryset = Station.objects.all()
    serializer_class = StationSerializer