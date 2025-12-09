from django.db import models

class Mahasiswa(models.Model):
    nama = models.CharField(max_length=255)
    npm = models.CharField(max_length=50)
    email = models.EmailField()
    alamat = models.TextField(blank=True)          # <-- baru
    no_hp = models.CharField(max_length=20, blank=True)  # <-- baru

    def __str__(self):
        return self.nama
