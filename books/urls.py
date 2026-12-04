from django.urls import path
from .views import asosiy,kitoblar_uchun, kitob_haqida

urlpatterns = [
    path('/asosiy/', asosiy),
    path('kitoblar/', kitoblar_uchun),
    path('kitob/', kitob_haqida, name='kitob_haqida'),
]