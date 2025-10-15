from django.db import models

# Create your models here.
class Libro(models.Model): 
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)
    anio_publicacion = models.CharField()
    resena= models.TextField(blank=True)

    def __str__(self):
        return f"{self.titulo}( {self.autor})"
    