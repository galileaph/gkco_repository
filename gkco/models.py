from django.db import models

# Tablas existentes (NO gestionadas por Django)
class CategoriaProducto(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)

    class Meta:
        db_table = "categoria_productos"
        managed = False

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(null=True, blank=True)
    imagen = models.CharField(max_length=255, null=True, blank=True)  # almacena '/img/archivo.jpg'
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.ForeignKey(CategoriaProducto, null=True, blank=True, on_delete=models.SET_NULL, db_column="categoria_id")

    class Meta:
        db_table = "productos"
        managed = False

    def __str__(self):
        return self.nombre

    @property
    def static_image_path(self):
        """
        Convierte '/img/bag.jpg' en 'img/bag.jpg' para usar con {% static ... %}
        """
        if not self.imagen:
            return None
        return f"img/{self.imagen.lstrip('/').split('/', 1)[1]}"
        

class PromocionMensual(models.Model):
    id = models.AutoField(primary_key=True)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, db_column="producto_id")
    precio_anterior = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    precio_actual = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    fecha_inicio = models.DateField(null=True, blank=True)
    fecha_fin = models.DateField(null=True, blank=True)

    class Meta:
        db_table = "promociones_mensuales"
        managed = False

    def __str__(self):
        return f"Promo: {self.producto.nombre if self.producto_id else self.id}"

#Tablas gestionadas por Django

class Noticia(models.Model):
    fecha = models.DateField()
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    imagen = models.CharField(max_length=255, null=True, blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "gkco_noticia"


class Contacto(models.Model):
    nombre = models.CharField(max_length=150)
    email = models.EmailField()
    mensaje = models.TextField()
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "gkco_contacto"

    def __str__(self):
        return f"{self.nombre} <{self.email}>"


