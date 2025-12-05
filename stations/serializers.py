from rest_framework import serializers
from .models import Station

class StationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Station
        # Chọn các trường bạn muốn trả về trong API
        fields = ['id', 'name', 'address', 'lat', 'lng', 'status', 'ports']