from django.db import models


class Redsocial(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nombre")
    link = models.URLField(verbose_name="Enlace")

    class Meta:
        verbose_name = "Red Social"
        verbose_name_plural = "Redes Sociales"
        ordering = ["name"]

    def __str__(self):
        return self.name