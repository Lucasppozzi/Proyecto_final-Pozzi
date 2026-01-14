# Proyecto Final - Curso Python/Django

**Alumno:** Lucas Pozzi
**Proyecto:** Blog Personal "Pozzi Blog"

## Descripción
Este es el proyecto final para el curso de Python y Django. Consiste en una aplicación de Blog que permite gestionar publicaciones (Páginas), usuarios y mensajería interna.

## Funcionalidades
- **Gestión de Páginas (CRUD):** Creación, lectura, edición y borrado de publicaciones con imágenes.
- **Usuarios:** Registro de nuevos usuarios, inicio de sesión y cierre de sesión.
- **Perfil:** Vista con los datos del usuario logueado.
- **Mensajería:** Sistema de envío y recepción de mensajes entre usuarios registrados.
- **Sobre mí:** Sección con información del desarrollador.

## Tecnologías utilizadas
- **Framework:** Django 5.0
- **Base de Datos:** SQLite3
- **Frontend:** Bootstrap 5 y FontAwesome para iconos.
- **Librerías Extra:** - `Pillow` (para el manejo de imágenes).
  - `django-ckeditor` (para el contenido enriquecido).

## Instalación y uso
1. Clonar el repositorio.
2. Crear un entorno virtual: `python -m venv venv`.
3. Activar el entorno virtual.
4. Instalar dependencias: `pip install -r requirements.txt`.
5. Ejecutar migraciones: `python manage.py migrate`.
6. Correr el servidor: `python manage.py runserver`.