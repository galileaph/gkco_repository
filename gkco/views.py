from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.conf import settings
import os, requests
from .models import Producto, PromocionMensual, Noticia, Contacto
from django.contrib import messages

def index(request):
    return render(request, "index.html")

def empresa(request):
    return render(request, 'empresa.html')

def products(request):
    products = Producto.objects.all()
    return render(request, "products.html", {"products": products})

def deals(request):
    promos = (PromocionMensual.objects
              .select_related("producto")
              .order_by("-fecha_inicio"))
    return render(request, "deals.html", {"promos": promos})

def location(request):
    return render(request, "location.html")

def news(request):
    noticias = Noticia.objects.all()
    return render(request, "news.html", {"news": noticias})

def contact(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        email = request.POST.get("email", "").strip()
        mensaje = request.POST.get("mensaje", "").strip()

        if nombre and email and mensaje:
            Contacto.objects.create(nombre=nombre, email=email, mensaje=mensaje)
            messages.success(request, "Tu mensaje ha sido enviado correctamente.")
            return redirect("contact")
        else:
            messages.error(request, "Por favor completa todos los campos.")

    return render(request, "contact.html")

def clima_page(request):
    return render(request, "clima.html")

def clima_api(request):
    ciudad = request.GET.get("ciudad", "New York")
    api_key = settings.OPENWEATHER_API_KEY
    url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={api_key}&units=metric&lang=es"

    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()  # lanza excepción si status != 200
        data = resp.json()

        if data.get("cod") != 200:
            return JsonResponse({"error": data.get("message", "Ciudad no encontrada")}, status=404)

        resultado = {
            "city": data.get("name"),
            "country": data["sys"].get("country"),
            "temp": data["main"].get("temp"),
            "humidity": data["main"].get("humidity"),
            "wind_speed": data["wind"].get("speed"),
            "description": data["weather"][0].get("description") if data.get("weather") else "",
            "icon": data["weather"][0].get("icon") if data.get("weather") else "",
        }

        return JsonResponse(resultado)
    except requests.RequestException as e:
        return JsonResponse({"error": str(e)}, status=500)