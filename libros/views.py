from django.shortcuts import render , redirect, get_object_or_404
#from django.http import HttpResponse
from .models import Libro

# Create your views here.
"""def lista_libros(request):
    return HttpResponse("<h1>Bienvenido a la Biblioteca </h1>"
    "<p>Aquí podrás registrar y ver tus libros.</p>")
"""

def inicio (request): 
    return render(request, 'libros/inicio.html')

def lista_libros(request):
    libros=Libro.objects.all()
    return render(request, 'libros/lista_libros.html', {'libros': libros})

def agregar_libro(request):
    if request.method == 'POST':
        titulo=request.POST ['titulo']
        autor= request.POST ['autor']
        genero = request.POST ['genero']
        anio = request.POST ['anio']
        resena= request.POST ['resena']

        Libro.objects.create(
            titulo=titulo,
            autor= autor,
            genero=genero,
            anio_publicacion = anio,
            resena = resena
        )
        return redirect('lista_libros')
    
    return render(request, 'libros/agregar_libro.html')

def editar_libro(request, id):
    libro = get_object_or_404 (Libro, id=id)
    if request.method == 'POST' :
        libro.titulo = request.POST ['titulo']
        libro.autor= request.POST ['autor']
        libro. genero = request.POST ['genero']
        libro.anio = request.POST ['anio']
        libro.resena= request.POST ['resena']
        libro.save()
        return redirect ('lista_libros')
    return render(request,'libros/editar_libro.html', {'libro' : libro})

def eliminar_libro(request, id): 
    libro= get_object_or_404(Libro, id=id)
    if request.method == 'POST':
        libro.delete()
        return redirect ('lista_libros')
    return render(request, 'libros/eliminar_libro.html', {'libro':libro})

    