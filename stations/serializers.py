#from rest_framework import serializers
#from .models import Station, StationImage

#class StationImageSerializer(serializers.ModelSerializer):
    # Tạo trường url riêng để đảm bảo luôn có https://
    #image_url = serializers.SerializerMethodField()

    #class Meta:
        #model = StationImage
        #fields = ['id', 'image_url']

    #def get_image_url(self, obj):
        #request = self.context.get('request')
        #if obj.image:
            # Nhờ cấu hình SSL bạn vừa thêm, hàm này giờ sẽ trả về https://... chuẩn 100%
            #return request.build_absolute_uri(obj.image.url)
        #return None

#class StationSerializer(serializers.ModelSerializer):
    #extra_images = StationImageSerializer(many=True, read_only=True)
    #image_url = serializers.SerializerMethodField()

    #class Meta:
        #model = Station
        #fields = ['id', 'name', 'address', 'lat', 'lng', 'status', 'ports', 'image_url', 'extra_images']

    #def get_image_url(self, obj):
        #request = self.context.get('request')
        #if obj.image:
            #return request.build_absolute_uri(obj.image.url)
        #return None

from rest_framework import serializers
from .models import Station, StationImage

class StationImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = StationImage
        fields = ['id', 'image'] # Chỉ trả về đường dẫn gốc

class StationSerializer(serializers.ModelSerializer):
    extra_images = StationImageSerializer(many=True, read_only=True)

    class Meta:
        model = Station
        fields = ['id', 'name', 'address', 'lat', 'lng', 'status', 'ports', 'image', 'extra_images']