from django import forms
from .models import Autor, GeneroIdioma, Titulo
from datetime import datetime

class AutorForm(forms.ModelForm):
    # Campo de texto (sin calendario) con label y placeholder
    fecha_de_nacimiento = forms.CharField(
        required=False,
        label='Fecha de nacimiento',
        widget=forms.TextInput(attrs={'placeholder': 'dd/mm/aaaa'})
    )

    class Meta:
        model = Autor
        fields = ['nombre', 'apellido', 'fecha_de_nacimiento']

    def clean_fecha_de_nacimiento(self):
        s = self.cleaned_data.get('fecha_de_nacimiento')
        if not s:
            return None
        s = s.strip()
        for fmt in ('%d/%m/%Y', '%d-%m-%Y', '%Y-%m-%d'):
            try:
                return datetime.strptime(s, fmt).date()
            except ValueError:
                pass
        raise forms.ValidationError(
            'Formato inválido. Usá 19/12/1965, 19-12-1965 o 1965-12-19.'
        )

class GeneroIdiomaForm(forms.ModelForm):
    class Meta:
        model = GeneroIdioma
        fields = ['genero', 'idioma']

class TituloForm(forms.ModelForm):
    class Meta:
        model = Titulo
        fields = ['nombre_libro', 'editorial', 'saga', 'numero_paginas']

class BusquedaTituloForm(forms.Form):
    titulo = forms.CharField(
        label='Búsqueda de libro',
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Escribí el título...'})
    )
