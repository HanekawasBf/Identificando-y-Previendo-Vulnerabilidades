from django.shortcuts import render
from .forms import BusquedaForm
from .models import Libro


def buscar_libros(termino):
    # Consulta parametrizada: el valor va en la lista de parámetros,
    # separado de la instrucción SQL (%s es un marcador, no concatenación)
    return list(Libro.objects.raw(
        "SELECT * FROM catalogo_libro WHERE titulo LIKE %s",
        ['%' + termino + '%'],
    ))


def buscar(request):
    resultados = None
    termino = ''
    form = BusquedaForm(request.GET or None)

    if form.is_valid():  # 1) Validación en el backend
        termino = form.cleaned_data['q']
        resultados = buscar_libros(termino)  # 2) Consulta parametrizada

    return render(request, 'catalogo/buscar.html', {
        'form': form,
        'termino': termino,
        'resultados': resultados,
    })
