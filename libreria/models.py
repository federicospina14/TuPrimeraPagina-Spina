from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    fecha_de_nacimiento = models.DateField(null=True, blank=True)  

    def __str__(self):
        return f"{self.apellido}, {self.nombre}"

class GeneroIdioma(models.Model):
    genero = models.CharField(max_length=100)
    idioma = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.genero} - {self.idioma}"

class Titulo(models.Model):
    nombre_libro = models.CharField(max_length=200)
    editorial = models.CharField(max_length=200)
    saga = models.CharField(max_length=200, blank=True)
    numero_paginas = models.IntegerField()
    autor = models.ForeignKey('Autor', on_delete=models.SET_NULL, null=True, blank=True)
    clasificacion = models.ForeignKey(GeneroIdioma, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.nombre_libro
