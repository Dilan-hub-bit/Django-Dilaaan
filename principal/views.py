

from django.shortcuts import render
from django.http import HttpResponse

def pruebas_view(request):
    """
    Funcion que maneja la ruta /pruebas.
    """
    
    mensaje_html = """
    <div style='text-align: center; padding: 50px; background-color: #f0f8ff;'>
        <h1 style='color: #007bff;'> Bienvenido a Django de Dilan </h1>
        <hr style='width: 50%; border-color: #007bff;'>
        <p style='font-size: 1.2em;'>
            Este mensaje es una prueba de la respuesta directa (HttpResponse). 
        </p>
        <p style='font-size: 1.1em;'>
            Ingenieria de Sistemas - 4to Semestre
        </p>
    </div>
    """
    return HttpResponse(mensaje_html)



def template_view(request):
    """
    Funcion que maneja la ruta /template y renderiza index.html.
    """
    
    return render(request, 'principal/index.html', {})