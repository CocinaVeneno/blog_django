# Blog Django - Checkpoint 9

Blog web desarrollado con Django. En este checkpoint los posts se guardan en una base de datos SQLite, se administran desde el panel de Django y se muestran en el sitio con el ORM.

Repositorio: `blog_django`

## Requisitos

- **Python 3.12 o superior.** El proyecto usa Django 6.1, que no funciona con versiones anteriores de Python.
- Git.

Para ver qué versión de Python tenés instalada:

```bash
python --version
```

## Descripción

El sitio tiene tres páginas:

| Página | Ruta | Qué muestra |
|---|---|---|
| Inicio | `/` | Bienvenida y los 3 últimos posts publicados |
| Posts | `/posts/` | Todos los posts publicados, del más nuevo al más viejo |
| Acerca de | `/acerca/` | Información sobre el autor y el objetivo del blog |

### Modelo `Post`

Está en `posts/models.py`:

| Campo | Tipo | Detalle |
|---|---|---|
| `titulo` | `CharField` | Máximo 200 caracteres |
| `contenido` | `TextField` | Texto del post |
| `autor` | `CharField` | Por defecto "Lucas Cook" |
| `fecha_creacion` | `DateTimeField` | `auto_now_add=True`: se completa sola al crear el post |
| `estado` | `CharField` con `choices` | Borrador, Publicado o Archivado |

El método `__str__` devuelve el título, así cada post se ve por su nombre en el admin.

Las views consultan la base con el ORM, sin escribir SQL:

```python
Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
```

Por eso en el sitio solo aparecen los posts con estado **Publicado**. Los borradores y los archivados se ven únicamente en el admin.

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

Crear la base de datos y sus tablas (genera `db.sqlite3` en la raíz del proyecto):

```bash
python manage.py migrate
```

(Opcional) Cargar los posts de ejemplo que están en `posts/fixtures/posts.json`:

```bash
python manage.py loaddata posts
```

## Panel de administración

1. Crear un superusuario (pide nombre de usuario, email y contraseña):

   ```bash
   python manage.py createsuperuser
   ```

2. Levantar el servidor:

   ```bash
   python manage.py runserver
   ```

3. Entrar a http://127.0.0.1:8000/admin/ con ese usuario.
4. En la sección **Posts** se pueden crear, editar y borrar publicaciones. La lista muestra título, autor, estado y fecha de creación, y tiene filtros por estado y autor y un buscador.

`db.sqlite3` no se sube al repositorio (está en `.gitignore`). Cada persona crea su base local con `migrate`.

## Ejecutar el servidor

```bash
python manage.py runserver
```

- Inicio: http://127.0.0.1:8000/
- Posts: http://127.0.0.1:8000/posts/
- Acerca de: http://127.0.0.1:8000/acerca/
- Admin: http://127.0.0.1:8000/admin/

Para detener el servidor: `Ctrl + C`.

## Actualizar los posts de ejemplo

Si cargás posts nuevos desde el admin y querés guardarlos en `posts/fixtures/posts.json`:

```bash
python -X utf8 manage.py dumpdata posts --indent 2 -o posts/fixtures/posts.json
```

El `-X utf8` hace que el archivo se guarde en UTF-8 también en Windows, así las tildes no se rompen.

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
    ├── admin.py          # Registro de Post y clase PostAdmin
    ├── models.py         # Modelo Post
    ├── urls.py
    ├── views.py          # Consultas con el ORM
    ├── migrations/
    │   └── 0001_initial.py
    ├── fixtures/
    │   └── posts.json    # Posts de ejemplo
    ├── templates/
    │   └── posts/
    │       ├── base.html
    │       ├── inicio.html
    │       ├── lista_posts.html
    │       └── acerca.html
    └── static/
        └── posts/
            └── css/
                └── estilos.css
```

## Aplicaciones

- `posts`: aplicación principal del blog. Tiene el modelo `Post`, el admin, las rutas, las views, los templates y el CSS.

## Autor

Lucas Cook
