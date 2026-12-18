from django.shortcuts import render

from .models import Post


def inicio(request):
    # Los 3 últimos posts publicados, para mostrarlos en la portada
    ultimos_posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")[:3]
    context = {
        "posts": ultimos_posts
    }
    return render(request, "posts/inicio.html", context)


def acerca(request):
    return render(request, "posts/acerca.html")


def lista_posts(request):
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    context = {
        "posts": posts
    }
    return render(request, "posts/lista_posts.html", context)
