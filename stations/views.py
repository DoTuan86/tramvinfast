from django.shortcuts import render
from rest_framework import viewsets
from .models import Station
from .serializers import StationSerializer

def map_view(request):
    return render(request, 'index.html')

class StationViewSet(viewsets.ModelViewSet):
    queryset = Station.objects.all()
    serializer_class = StationSerializer