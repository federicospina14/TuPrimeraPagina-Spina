from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('autor/nuevo/', views.crear_autor, name='crear_autor'),
    path('genero-idioma/nuevo/', views.crear_genero_idioma, name='crear_genero_idioma'),
    path('titulo/nuevo/', views.crear_titulo, name='crear_titulo'),

    path('buscar/', views.buscar_titulo, name='buscar_titulo'),
]
