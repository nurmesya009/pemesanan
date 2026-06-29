from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Kapal(models.Model):
    nama_kapal    = models.CharField(max_length=100)
    kapasitas_penumpang      = models.IntegerField()

class RuteJadwal(models.Model):
        kapal = models.ForeignKey(Kapal, on_delete=models.CASCADE)
        pelabuhan_asal = models.CharField(max_length=100)
        pelabuhan_tujuan = models.CharField(max_length=100)

class Penumpang(models.Model):
    nik = models.CharField(max_length=16)
    nama_lengkap = models.CharField(max_length=100)

class PesananTiket(models.Model):
    kode_booking = models.CharField(max_length=20, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

class DetailTiket(models.Model):
    pesanan = models.ForeignKey(PesananTiket, on_delete=models.CASCADE)
    Penumpang = models.ForeignKey(Penumpang, on_delete=models.CASCADE)