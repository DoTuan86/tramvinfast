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

    def __str__(self):
        return self.name