# Django Blog Website

A Django blog website with user authentication, blog post creation, image uploads, comments, likes, and search.

## Project Overview

This repository contains a Django-powered blog application using SQLite and local media uploads. The app includes a custom signup/signin flow, blog post management, comment functionality, and a responsive front-end.

## Features

- User registration and login
- Create, edit, and delete blog posts
- Image upload for posts
- Commenting on posts
- Like posts
- Search posts by title and content
- User profile page
- Local media and static asset handling

## Technology Stack

- Python
- Django
- SQLite
- Pillow
- django-allauth
- Bootstrap for front-end layout

## Dependencies

The application uses the packages defined in `requirements.txt`:

- `asgiref`
- `django`
- `Pillow`
- `sqlparse`
- `tzdata`

## Installation

1. Clone the repository:

```powershell
git clone https://github.com/Ankittt-NJ/Python-Django-Blog-Website.git
cd "Python-Django-Blog-Website"
```

2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Apply database migrations:

```powershell
python manage.py makemigrations
python manage.py migrate
```

5. Run the development server:

```powershell
python manage.py runserver
```

6. Open the site:

```text
http://127.0.0.1:8000/
```

## Project Structure

- `myproject/` — Django settings, URL configuration, and WSGI/ASGI entry points
- `myapp/` — app models, views, URL routes, and admin configuration
- `templates/` — HTML page templates
- `static/` — static CSS, JavaScript, and asset files
- `media/` — uploaded image files
- `db.sqlite3` — local SQLite database file

## Database

This project uses SQLite by default. No external database server is required for development.

## Notes

- The app is configured with `DEBUG = True` for local development.
- Media files are served from `media/` during development.
- If model changes are made, run `makemigrations` and `migrate` again.

## GitHub Remote

The repository is connected to the GitHub remote origin at:

- `https://github.com/Ankittt-NJ/Python-Django-Blog-Website.git`

