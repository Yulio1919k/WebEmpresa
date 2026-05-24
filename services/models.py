from django.db import models


class Service(models.Model):
    title = models.CharField(max_length=200,verbose_name="Título")
    subtitle = models.CharField(max_length=200,verbose_name="Subtítulo")
    imagen = models.ImageField(upload_to="services/",blank=True,null=True,verbose_name="Imagen")
    content = models.TextField(verbose_name="Contenido")
    link = models.URLField(verbose_name="Link",blank=True,null=True,
        help_text="Link de Contenido (Opcional)"
    )

    class Meta:
        verbose_name = "Servicio"
        verbose_name_plural = "Servicios"
        ordering = ["title"]

    def __str__(self):
        return self.title