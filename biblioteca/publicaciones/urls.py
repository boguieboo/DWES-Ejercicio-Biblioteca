from . import views
from django.urls import path

urlpatterns = [
    path('autores/', views.autores_lista.as_view(), name='autores_lista'),
    path('autores/nuevo/', views.crear_autor.as_view(), name='crear_autor'),
    path('publicaciones/', views.publicaciones_lista.as_view(), name='publicaciones_lista'),
    path('publicaciones/nuevo/', views.crear_publicacion.as_view(), name='crear_publicacion'),  
]
