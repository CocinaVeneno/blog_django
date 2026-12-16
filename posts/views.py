from django.shortcuts import render

# Posts de ejemplo (los mismos del blog de consola de los módulos anteriores).
# Por ahora están en una lista: más adelante van a venir de la base de datos.
POSTS = [
    {
        "titulo": "Workflows con n8n y Webhooks",
        "contenido": "Cómo recibir datos con un Webhook y procesarlos paso a paso en un workflow de n8n.",
        "autor": "Lucas Cook",
        "tags": ["n8n", "Backend", "JavaScript"],
        "estado": "publicado",
    },
    {
        "titulo": "Contenedorización de microservicios con Docker",
        "contenido": "Cómo empaquetar cada microservicio en su propio contenedor y desplegarlo en un VPS.",
        "autor": "Lucas Cook",
        "tags": ["Docker", "Backend"],
        "estado": "borrador",
    },
    {
        "titulo": "Creación de Chatbots avanzados con Botpress",
        "contenido": "Cómo diseñar flujos de conversación en Botpress y sumarles lógica con JavaScript.",
        "autor": "Lucas Cook",
        "tags": ["Botpress", "JavaScript"],
        "estado": "archivado",
    },
    {
        "titulo": "Automatizando tareas repetitivas con Python",
        "contenido": "Scripts simples en Python para renombrar archivos, leer datos y ahorrar tiempo todos los días.",
        "autor": "Lucas Cook",
        "tags": ["Python", "Backend"],
        "estado": "publicado",
    },
    {
        "titulo": "Agentes de IA conectados a n8n",
        "contenido": "Cómo sumar un modelo de IA a un workflow para que responda mensajes y tome decisiones.",
        "autor": "Lucas Cook",
        "tags": ["IA", "n8n"],
        "estado": "publicado",
    },
    {
        "titulo": "Cómo estoy construyendo este blog",
        "contenido": "El recorrido del proyecto: de estructuras de datos en Python a una aplicación web con Django.",
        "autor": "Lucas Cook",
        "tags": ["Python", "Django"],
        "estado": "borrador",
    },
]


def inicio(request):
    return render(request, "posts/inicio.html")


def acerca(request):
    return render(request, "posts/acerca.html")


def lista_posts(request):
    return render(request, "posts/lista_posts.html", {"posts": POSTS})
