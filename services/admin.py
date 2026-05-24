from django.contrib import admin
from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ["title", "subtitle", "image_preview"]
    search_fields = ["title", "subtitle"]
    readonly_fields = ["image_preview"]

    def image_preview(self, obj):
        from django.utils.html import format_html
        if obj.imagen:
            return format_html(
                '<img src="{}" style="height:50px; border-radius:4px;" />',
                obj.imagen.url,
            )
        return "Sin imagen"

    image_preview.short_description = "Vista previa"