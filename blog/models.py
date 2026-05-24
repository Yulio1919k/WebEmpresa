from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nombre")

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="Título")
    content = models.TextField(verbose_name="Contenido")
    published = models.DateField(verbose_name="Fecha de publicación")
    image = models.ImageField(
        upload_to="blog/", blank=True, null=True, verbose_name="Imagen"
    )
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name="Autor"
    )
    categories = models.ManyToManyField(
        Category, blank=True, verbose_name="Categorías"
    )

    class Meta:
        verbose_name = "Entrada"
        verbose_name_plural = "Entradas"
        ordering = ["-published"]

    def __str__(self):
        return self.title