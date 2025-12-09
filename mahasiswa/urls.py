from django.urls import path
from . import views
urlpatterns = [
    path('input/', views.input_mahasiswa, name='input_mahasiswa'),
]
