from django.db import models


class Post(models.Model):
    # Opciones del campo estado: (valor que se guarda, texto que se muestra)
    ESTADOS = [
        ("borrador", "Borrador"),
        ("publicado", "Publicado"),
        ("archivado", "Archivado"),
    ]

    titulo = models.CharField("título", max_length=200)
    contenido = models.TextField()
    autor = models.CharField(max_length=100, default="Lucas Cook")
    fecha_creacion = models.DateTimeField("fecha de creación", auto_now_add=True)
    estado = models.CharField(max_length=10, choices=ESTADOS, default="borrador")

    class Meta:
        ordering = ["-fecha_creacion"]
        verbose_name = "post"
        verbose_name_plural = "posts"

    def __str__(self):
        return self.titulo
