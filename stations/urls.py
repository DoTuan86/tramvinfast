from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StationViewSet

# Tạo một router và đăng ký ViewSet
router = DefaultRouter()
router.register(r'stations', StationViewSet, basename='station')

# URLs của API sẽ được router tự động tạo ra
urlpatterns = [
    path('', include(router.urls)),
]
