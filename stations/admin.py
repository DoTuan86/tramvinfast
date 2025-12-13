from django.contrib import admin
from .models import Station, StationImage

# Tạo giao diện thêm ảnh phụ ngay trong trang sửa Station
class StationImageInline(admin.TabularInline):
    model = StationImage
    extra = 1 # Số dòng trống hiển thị mặc định để thêm ảnh mới

class StationAdmin(admin.ModelAdmin):
    inlines = [StationImageInline]
    list_display = ['name', 'status', 'ports'] # Hiển thị thêm cột cho dễ nhìn

# Đăng ký lại
#admin.site.unregister(Station) # Hủy đăng ký cũ nếu có
admin.site.register(Station, StationAdmin)
# admin.site.register(StationImage) # Không cần đăng ký riêng cái này nữa