from django.shortcuts import render, redirect
from .forms import AutorForm, GeneroIdiomaForm, TituloForm, BusquedaTituloForm
from .models import Titulo

def home(request):
    libros = Titulo.objects.all()
    return render(request, 'base/home.html', {'libros': libros})

def crear_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AutorForm()
    return render(request, 'autor/autor_form.html', {'form': form})

def crear_genero_idioma(request):
    if request.method == 'POST':
        form = GeneroIdiomaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = GeneroIdiomaForm()
    return render(request, 'genero_idioma/genero_idioma_form.html', {'form': form})

def crear_titulo(request):
    if request.method == 'POST':
        form = TituloForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TituloForm()
    return render(request, 'titulo/titulo_form.html', {'form': form})

def buscar_titulo(request):
    resultados = None
    form = BusquedaTituloForm(request.GET or None)
    if form.is_valid():
        q = form.cleaned_data['titulo']
        resultados = Titulo.objects.filter(nombre_libro__icontains=q)
    return render(request, 'buscar/buscar.html', {'form': form, 'resultados': resultados})
