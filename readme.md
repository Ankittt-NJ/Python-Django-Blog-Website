# 🚀 Django Blog Website

A full-featured Django blog application with user authentication, post management, image uploads, comments, likes, and search functionality. Built with a responsive Bootstrap frontend and SQLite database.

---

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation Guide](#installation-guide)
- [Running the Application](#running-the-application)
- [Database Models](#database-models)
- [Configuration Notes](#configuration-notes)
- [Usage Guide](#usage-guide)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

- **User Authentication**: Secure registration and login system
- **Blog Post Management**: Create, edit, and delete your own posts
- **Media Upload**: Upload images for blog posts (JPEG, PNG, etc.)
- **Comments System**: Add and view comments on posts
- **Like Functionality**: Like or unlike blog posts
- **Search Feature**: Find posts by title or content
- **User Profiles**: Personalized user profile pages with profile editing
- **Contact Form**: Get in touch feature with contact management
- **Responsive Design**: Mobile-friendly Bootstrap-based interface
- **View Tracking**: Track the number of views per post
- **Reading Time**: Automatic reading time calculation for posts

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Backend Framework** | Django 4.2 |
| **Database** | SQLite |
| **Image Processing** | Pillow |
| **Authentication** | Django Auth + django-allauth |
| **Frontend Framework** | Bootstrap 5 |
| **Language** | Python 3.x |

---

## 📁 Project Structure

```
Python-Django-Blog-Website/
├── myproject/                      # Django project settings
│   ├── settings.py                 # Main configuration
│   ├── urls.py                     # URL routing
│   ├── wsgi.py                     # WSGI entry point
│   └── asgi.py                     # ASGI entry point
│
├── myapp/                          # Main Django application
│   ├── models.py                   # Database models (Post, Comment, etc.)
│   ├── views.py                    # View logic
│   ├── urls.py                     # App-level URL patterns
│   ├── admin.py                    # Django admin configuration
│   └── migrations/                 # Database migration files
│
├── templates/                      # HTML templates
│   ├── index.html                  # Home page
│   ├── blog.html                   # Blog listing
│   ├── post-details.html           # Individual post view
│   ├── create.html                 # Create post form
│   ├── postedit.html               # Edit post form
│   ├── signin.html                 # Login page
│   ├── signup.html                 # Registration page
│   ├── profile.html                # User profile page
│   ├── profileedit.html            # Edit profile form
│   ├── search.html                 # Search results page
│   ├── contact.html                # Contact page
│   ├── header.html                 # Header component
│   └── footer.html                 # Footer component
│
├── static/                         # Static files
│   ├── assets/
│   │   ├── css/                    # Stylesheets
│   │   ├── js/                     # JavaScript files
│   │   ├── images/                 # Static images
│   │   └── fonts/                  # Font files
│   └── vendor/                     # Third-party libraries
│       ├── bootstrap/              # Bootstrap CSS/JS
│       └── jquery/                 # jQuery library
│
├── media/                          # User-uploaded files
│   └── images/posts/               # Blog post images
│
├── db.sqlite3                      # SQLite database
├── manage.py                       # Django management script
├── requirements.txt                # Python dependencies
└── readme.md                       # This file
```

---

## 📌 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** ([Download](https://www.python.org/downloads/))
- **Git** ([Download](https://git-scm.com/downloads))
- **pip** (comes with Python)

### Verify Installation:
```powershell
python --version
git --version
pip --version
```

---

## 🔧 Installation Guide

### Step 1: Clone the Repository

```powershell
git clone https://github.com/Utkarshgoyl/Python-Django-Blog-Website.git
cd "Python-Django-Blog-Website"
```

### Step 2: Create Virtual Environment

```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.venv\Scripts\Activate.ps1
```

**Note**: If you encounter an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

**Installed Packages**:
- `Django` - Web framework
- `Pillow` - Image processing
- `asgiref` - ASGI reference implementation
- `sqlparse` - SQL parsing
- `tzdata` - Timezone data

### Step 4: Database Setup

```powershell
# Create migration files from models
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate
```

### Step 5: Create Superuser (Admin)

```powershell
python manage.py createsuperuser
```

Follow the prompts to set username, email, and password.

---

## 🚀 Running the Application

### Start Development Server

```powershell
python manage.py runserver
```

The server will start at: **http://127.0.0.1:8000/**

### Accessing the Admin Panel

Navigate to: **http://127.0.0.1:8000/admin/**

Log in with your superuser credentials created in Step 5.

---

## 🗄️ Database Models

### **Post Model**
Represents a blog post.

| Field | Type | Description |
|-------|------|-------------|
| `postname` | CharField | Title of the post (max 600 chars) |
| `image` | ImageField | Blog post image (optional) |
| `content` | TextField | Full post content |
| `time` | CharField | Publication date |
| `likes` | IntegerField | Number of likes (default: 0) |
| `view_count` | IntegerField | Number of views (default: 0) |
| `user` | ForeignKey | Author (links to User model) |

**Methods**:
- `get_reading_time()` - Calculates estimated reading time based on word count

---

### **Comment Model**
Represents comments on posts.

| Field | Type | Description |
|-------|------|-------------|
| `content` | CharField | Comment text (max 200 chars) |
| `time` | CharField | Comment timestamp |
| `post` | ForeignKey | Associated post |
| `user` | ForeignKey | Comment author |

---

### **LoginDetail Model**
Tracks user login information.

| Field | Type | Description |
|-------|------|-------------|
| `user` | OneToOneField | Associated user account |
| `username` | CharField | Username (max 150 chars) |
| `email` | EmailField | User email |
| `created_at` | DateTimeField | Account creation time |
| `last_login_at` | DateTimeField | Last login timestamp |

---

### **Contact Model**
Stores contact form submissions.

| Field | Type | Description |
|-------|------|-------------|
| `name` | CharField | Sender's name (max 600 chars) |
| `email` | EmailField | Sender's email |
| `subject` | CharField | Message subject (max 1000 chars) |
| `message` | CharField | Message content (max 10000 chars) |

---

## ⚙️ Configuration Notes

### Development Settings

The application is configured with the following in `myproject/settings.py`:

```python
DEBUG = True                    # Enable debug mode for development
ALLOWED_HOSTS = ['*']           # Accept requests from any host
SECRET_KEY = "..."              # Django secret key (keep secure in production)
```

### Media File Handling

- **Upload Path**: Media files are stored in `media/` directory
- **Image Posts**: Uploaded to `media/images/posts/`
- **During Development**: Django serves media files automatically

### Static Files

```powershell
# Collect static files (use for production)
python manage.py collectstatic --noinput
```

### Database

- **Type**: SQLite (`db.sqlite3`)
- **No Setup Required**: Database file is automatically created
- **Portable**: Entire database included in repository

---

## 💡 Usage Guide

### Creating a Blog Post

1. Log in to your account at http://127.0.0.1:8000/signin/
2. Navigate to Create Post
3. Fill in:
   - Post Title
   - Post Content
   - Image (optional)
4. Click "Publish"

### Commenting on Posts

1. Open any blog post
2. Scroll to the comments section
3. Enter your comment
4. Click "Post Comment"

### Liking Posts

1. Open a blog post
2. Click the "Like" button
3. Your like will be recorded

### Searching Posts

1. Use the search bar on the blog page
2. Enter keywords (searches titles and content)
3. View filtered results

### Editing Your Profile

1. Navigate to your Profile page
2. Click "Edit Profile"
3. Update your information
4. Save changes

### Contacting via Contact Form

1. Navigate to Contact page
2. Fill in your details (name, email, subject, message)
3. Submit the form

---

## 🐛 Troubleshooting

### Virtual Environment Activation Issues

**Problem**: `Activate.ps1` cannot be executed
**Solution**: Run this command:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Image Upload Not Working

**Problem**: Images not appearing after upload
**Solution**: Ensure `MEDIA_URL` and `MEDIA_ROOT` are configured in settings.py

### Migration Errors

**Problem**: Migration error when running `python manage.py migrate`
**Solution**:
```powershell
# Reset migrations (for development only)
python manage.py migrate myapp zero
python manage.py makemigrations
python manage.py migrate
```

### Port 8000 Already in Use

**Problem**: Port 8000 is already in use
**Solution**: Run on a different port:
```powershell
python manage.py runserver 8001
```

### Static Files Not Loading

**Problem**: CSS/JS files not loading
**Solution**: Run collectstatic:
```powershell
python manage.py collectstatic --noinput
```

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👤 Author

**Utkarsh Goyal**

Repository: [Python-Django-Blog-Website](https://github.com/Utkarshgoyl/Python-Django-Blog-Website)

---

## 📞 Support

For issues, questions, or contributions, please open an issue on the GitHub repository.

The repository is connected to the GitHub remote origin at:

- `https://github.com/Ankittt-NJ/Python-Django-Blog-Website.git`

