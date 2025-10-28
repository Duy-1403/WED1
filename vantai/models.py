from django.db import models

class KhachHang(models.Model):
    ten = models.CharField(max_length=100)
    so_dien_thoai = models.CharField(max_length=15)
    dia_chi = models.CharField(max_length=255)
    email = models.EmailField()

    def __str__(self):
        return self.ten
