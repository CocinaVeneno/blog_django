# Blog Django - Checkpoint 7

Proyecto base de un blog web desarrollado con Django.

Repositorio: `blog_django`

## Descripción

Este repositorio tiene la estructura inicial de un proyecto Django para construir un blog. Es el punto de partida del blog que venía haciendo por consola en los módulos anteriores, ahora como aplicación web.

Incluye:

- El proyecto Django `blog_project`, con el idioma en español (`es-ar`) y la zona horaria de Buenos Aires.
- La app `posts`, registrada en `INSTALLED_APPS` como `posts.apps.PostsConfig`.
- `.gitignore`, para no subir el entorno virtual ni la base de datos local.
- `requirements.txt` con las dependencias del proyecto.

Todavía no tiene modelos, vistas ni templates propios. Se van a agregar en los próximos checkpoints.

## Requisitos

- Python 3.12 o superior.
- Git.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/CocinaVeneno/blog_django.git
```

Entrar a la carpeta del proyecto:

```bash
cd blog_django
```

Crear el entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual:

En Windows (PowerShell):

```bash
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Aplicar las migraciones iniciales de Django (crea la base de datos local `db.sqlite3`):

```bash
python manage.py migrate
```

## Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador:

http://127.0.0.1:8000/

Para detener el servidor: `Ctrl + C`.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── blog_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── posts/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── migrations/
    ├── models.py
    ├── tests.py
    └── views.py
```

## Aplicaciones

- `posts`: aplicación principal del blog, para manejar las publicaciones.

## Autor

Lucas Cook
