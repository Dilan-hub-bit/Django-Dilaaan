# principal/urls.py

from django.urls import path
from . import views # Importa las vistas de nuestra app

urlpatterns = [
    # 3. Mapear la ruta 'pruebas'
    path('pruebas', views.pruebas_view, name='pruebas'),
    path('template', views.template_view, name='template'),
]