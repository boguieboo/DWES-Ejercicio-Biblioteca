from django import forms
from .models import Autor, Publicacion, Libro, Articulo, Unidad

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nombre', 'apellidos', 'fecha_nacimiento']
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'})
        }

class PublicacionForm(forms.ModelForm):
    class Meta:
        model = Publicacion
        fields = ['ISBN', 'titulo', 'fecha_publicacion', 'editorial', 'tipo', 'autor', 'unidad']
        widgets = {
            'fecha_publicacion': forms.DateInput(attrs={'type': 'date'}),
            'autor': forms.CheckboxSelectMultiple(),
            'unidad': forms.CheckboxSelectMultiple(),
        }   
class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ['ISBN', 'titulo', 'fecha_publicacion', 'editorial', 'tipo', 'autor', 'unidad', 'numero_paginas', 'genero']
        widgets = {
            'fecha_publicacion': forms.DateInput(attrs={'type': 'date'}),
            'autor': forms.CheckboxSelectMultiple(),
            'unidad': forms.CheckboxSelectMultiple(),
        }           
class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = ['ISBN', 'titulo', 'fecha_publicacion', 'editorial', 'tipo', 'autor', 'unidad', 'revista', 'numero_revista']
        widgets = {
            'fecha_publicacion': forms.DateInput(attrs={'type': 'date'}),
            'autor': forms.CheckboxSelectMultiple(),
            'unidad': forms.CheckboxSelectMultiple(),
        }           
class UnidadForm(forms.ModelForm):
    class Meta:
        model = Unidad
        fields = ['estado']     
        