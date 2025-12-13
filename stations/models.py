from django.db import models

class Station(models.Model):
    STATUS_CHOICES = [
        ('Available', 'Còn trống'),
        ('In Use', 'Đang sạc'),
        ('Offline', 'Ngoại tuyến'),
    ]

    name = models.CharField(max_length=255)
    address = models.TextField()
    lat = models.DecimalField(max_digits=9, decimal_places=6) # Vĩ độ
    lng = models.DecimalField(max_digits=9, decimal_places=6) # Kinh độ
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Offline')
    ports = models.PositiveIntegerField(default=1) # Số cổng sạc
    # upload_to='station_images/' nghĩa là ảnh sẽ lưu vào thư mục media/station_images/
    image = models.ImageField(upload_to='station_images/', blank=True, null=True)

    def __str__(self):
        return self.name


# --- THÊM MODEL MỚI NÀY ---
class StationImage(models.Model):
    # Liên kết với Station. related_name='extra_images' giúp ta gọi ngược từ Station dễ dàng
    station = models.ForeignKey(Station, related_name='extra_images', on_delete=models.CASCADE)
    # Lưu ảnh phụ vào thư mục riêng cho gọn
    image = models.ImageField(upload_to='station_extra_images/')

    def __str__(self):
        return f"Ảnh của trạm {self.station.name}"