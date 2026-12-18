from django.contrib import admin

from .models import Post


class PostAdmin(admin.ModelAdmin):
    # Columnas de la lista de posts en /admin/
    list_display = ("titulo", "autor", "estado", "fecha_creacion")
    # Filtros del costado y buscador
    list_filter = ("estado", "autor")
    search_fields = ("titulo", "contenido")


admin.site.register(Post, PostAdmin)
