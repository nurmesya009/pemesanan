from django.db import models
from django.contrib.auth.models import User


class Kapal(models.Model):
    nama_kapal = models.CharField(max_length=100)
    kapasitas_penumpang = models.IntegerField()

    def __str__(self):
        return f"{self.nama_kapal} (Kapasitas: {self.kapasitas_penumpang})"

class Penumpang(models.Model):
    nik = models.CharField(max_length=16, unique=True)
    nama_lengkap = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nama_lengkap} ({self.nik})"

class RuteJadwal(models.Model):
    kapal = models.ForeignKey(Kapal, on_delete=models.CASCADE)
    pelabuhan_asal = models.CharField(max_length=100)
    pelabuhan_tujuan = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.kapal.nama_kapal} ({self.pelabuhan_asal} -> {self.pelabuhan_tujuan})"

class PesananTiket(models.Model):
    kode_booking = models.CharField(max_length=20, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rute_jadwal = models.ForeignKey(RuteJadwal, on_delete=models.CASCADE) 

    def __str__(self):
        return self.kode_booking

class DetailTiket(models.Model):
    pesanan = models.ForeignKey(PesananTiket, on_delete=models.CASCADE)
    penumpang = models.ForeignKey(Penumpang, on_delete=models.CASCADE)

    def __str__(self):
        return f"Detail: {self.pesanan.kode_booking} - {self.penumpang.nama_lengkap}"