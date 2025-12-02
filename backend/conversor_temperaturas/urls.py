from django.urls import path
from .views import ConversionTemperatura

urlpatterns = [
    path('convertir-temperatura/', ConversionTemperatura.as_view(), name='convertir-temperaturas'),
]
