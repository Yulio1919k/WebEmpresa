from django.contrib import admin
from .models import Category, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name"]
    search_fields = ["name"]


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "published", "image_preview"]
    list_filter = ["author", "categories", "published"]
    search_fields = ["title", "content"]
    date_hierarchy = "published"
    filter_horizontal = ["categories"]
    readonly_fields = ["image_preview"]

    def image_preview(self, obj):
        from django.utils.html import format_html
        if obj.image:
            return format_html(
                '<img src="{}" style="height:50px; border-radius:4px;" />',
                obj.image.url,
            )
        return "Sin imagen"

    image_preview.short_description = "Vista previa"