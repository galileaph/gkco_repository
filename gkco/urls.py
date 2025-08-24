from django.urls import path
from gkco import views

urlpatterns = [
    path("", views.index, name="index"),
    path('empresa/', views.empresa, name='empresa'), 
    path("products/", views.products, name="products"),
    path("deals/", views.deals, name="deals"),
    path("location/", views.location, name="location"),
    path("news/", views.news, name="news"),
    path("contact/", views.contact, name="contact"),
    path("clima/", views.clima_page, name="clima"),
    path("api/clima", views.clima_api, name="clima_api")
]
