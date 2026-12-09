from django.contrib import admin
from django.urls import path, include
from gestionEscolar import views

urlpatterns = [
    path('', views.index, name='index'),
    path('admin/', admin.site.urls),
    path('horarios/', include('gestionEscolar.urls')),
]
