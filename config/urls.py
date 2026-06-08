from django.contrib import admin
from django.urls import path, include  # Импортируй include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('travel.urls')), # Подключаем все пути из приложения travel
]