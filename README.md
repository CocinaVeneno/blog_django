# Blog Django - Checkpoint 8

Blog web desarrollado con Django. En este checkpoint el sitio ya tiene páginas HTML con herencia de templates, menú de navegación y estilos CSS.

Repositorio: `blog_django`

## Requisitos

- **Python 3.12 o superior.** El proyecto usa Django 6.1, que no funciona con versiones anteriores de Python.
- Git.

Para ver qué versión de Python tenés instalada:

```bash
python --version
```

## Descripción

Es el blog que venía haciendo por consola en los módulos anteriores, ahora como sitio web. Por ahora tiene tres páginas:

| Página | Ruta | Template |
|---|---|---|
| Inicio | `/` | `posts/inicio.html` |
| Posts | `/posts/` | `posts/lista_posts.html` |
| Acerca de | `/acerca/` | `posts/acerca.html` |

Cómo funciona cada página (Ruta -> Vista -> Template -> Estático):

1. `blog_project/urls.py` conecta las rutas de la app con `include("posts.urls")`.
2. `posts/urls.py` define un `path()` para cada página.
3. Cada view de `posts/views.py` devuelve su template con `render()`.
4. Todos los templates extienden de `posts/base.html`, que tiene el menú y carga el CSS con `{% load static %}` y `{% static 'posts/css/estilos.css' %}`.

Los posts de la página "Posts" son los mismos del blog de consola y por ahora están en una lista dentro de `views.py`. Más adelante van a salir de la base de datos.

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

- Inicio: http://127.0.0.1:8000/
- Posts: http://127.0.0.1:8000/posts/
- Acerca de: http://127.0.0.1:8000/acerca/

Para detener el servidor: `Ctrl + C`.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── blog_project/
│   ├── settings.py
│   ├── urls.py
│   └── ...
└── posts/
    ├── urls.py
    ├── views.py
    ├── templates/
    │   └── posts/
    │       ├── base.html
    │       ├── inicio.html
    │       ├── lista_posts.html
    │       └── acerca.html
    ├── static/
    │   └── posts/
    │       └── css/
    │           └── estilos.css
    └── ...
```

## Aplicaciones

- `posts`: aplicación principal del blog. Tiene las rutas, las views, los templates y el CSS del sitio.

## Autor

Lucas Cook
