
from django.contrib import admin
from django.urls import path, include


# Aqui estou definindo os endereços principais do sistema.
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('reservas.urls')),
]
