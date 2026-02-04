from django.shortcuts import render
from django.views.generic import ListView, CreateView
from .models import Autor, Publicacion

# Create your views here.
class autores_lista(ListView):
    model = Autor
    template_name = 'autor_list.html'
    context_object_name = 'autores'

class crear_autor(CreateView):
    model = Autor
    fields = ['nombre', 'apellidos', 'fecha_nacimiento']
    template_name = 'publicaciones/autor_form.html'
    success_url = '/autores/'

class publicaciones_lista(ListView):
     model = Publicacion
     template_name = 'publicacion_list.html'
     context_object_name = 'publicaciones'      

class crear_publicacion(CreateView):
        model = Publicacion
        fields = ['ISBN', 'titulo', 'fecha_publicacion', 'editorial', 'tipo', 'autor', 'unidad']
        template_name = 'publicaciones/publicacion_form.html'
        success_url = '/publicaciones/' 
