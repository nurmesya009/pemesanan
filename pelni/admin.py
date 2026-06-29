from django.contrib import admin

# Register your models here.
from .models import Kapal, RuteJadwal, Penumpang, PesananTiket, DetailTiket

admin.site.register(Kapal)
admin.site.register(RuteJadwal)
admin.site.register(Penumpang)
admin.site.register(PesananTiket)
admin.site.register(DetailTiket)