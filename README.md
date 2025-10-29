# Language Translation Bot

A Django-based language translation application powered by **Google Gemini AI** that allows students to translate queries, PDF files, and text documents.

## 🌟 Features

### ✅ Complete Authentication System
- Custom User model with role-based access control
- Two roles: **User** (default) and **Admin**
- User registration with email validation
- Secure login/logout functionality
- Protected dashboard requiring authentication
- Django admin panel for user management

### ✅ AI-Powered Translation (Gemini API)
- **Text Translation**: Translate any text to 19+ languages
- **File Upload**: Support for PDF and TXT files (max 5MB)
- **Smart Query Resolution**: Ask questions and get AI-powered answers
- **Context-Aware**: Provide context for better query responses
- **Translation History**: View all past translations
- **File History**: Track all uploaded and processed files

### ✅ Supported Languages
Spanish, French, German, Italian, Portuguese, Chinese, Japanese, Korean, Arabic, Russian, Hindi, Dutch, Swedish, Turkish, Polish, Vietnamese, Thai, Indonesian, English

### ✅ Database
- SQLite database
- Models: User, Translation, UploadedFile
- Automatic text extraction from files
- File metadata storage

```
Language Agnostic Bot/
├── .venv/                          # Virtual environment
├── language_bot/                   # Django project folder
│   ├── __init__.py
│   ├── settings.py                # Project settings
│   ├── urls.py                    # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── translator/                     # Main application
│   ├── migrations/
│   ├── templates/
│   │   └── translator/
│   │       ├── base.html          # Base template
│   │       ├── home.html          # Home page
│   │       ├── login.html         # Login page
│   │       ├── register.html      # Registration page
│   │       └── dashboard.html     # User dashboard
│   ├── __init__.py
│   ├── admin.py                   # Admin configuration
│   ├── apps.py
│   ├── forms.py                   # Authentication forms
│   ├── models.py                  # User model with roles
│   ├── urls.py                    # App URL configuration
│   └── views.py                   # View functions
├── db.sqlite3                      # SQLite database
└── manage.py                       # Django management script
```

## Features Implemented

### Authentication System
- ✅ Custom User model with role-based access control
- ✅ Two roles: **User** (default) and **Admin**
- ✅ User registration with email validation
- ✅ User login/logout functionality
- ✅ Password validation and security
- ✅ Protected dashboard (login required)
- ✅ Django admin panel with custom user management

### Database
- ✅ SQLite database configured
- ✅ Custom User model extending AbstractUser
- ✅ Role field for access control

### Templates
- ✅ Beautiful, responsive UI with gradient design
- ✅ Home page
- ✅ Login page
- ✅ Registration page
- ✅ User dashboard with role display
- ✅ Navigation with authentication state

## Setup and Installation

### Prerequisites
- Python 3.13+
- Virtual environment (already created)

### Installation Steps

1. **Activate the virtual environment:**
   ```bash
   .venv\Scripts\activate
   ```

2. **Install dependencies (already done):**
   ```bash
   pip install django
   ```

3. **Run migrations (already done):**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser:**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

6. **Access the application:**
   - Home page: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/
   - Login: http://127.0.0.1:8000/login/
   - Register: http://127.0.0.1:8000/register/

## User Roles

### User (Default Role)
- Can register and login
- Access to dashboard
- Can use translation services (to be implemented)

### Admin Role
- All user permissions
- Access to Django admin panel
- Can manage users
- Can assign roles
- Full system access

## Current Superuser Credentials
- **Username:** admin
- **Email:** admin@example.com
- **Password:** (as set during creation)
- **Role:** Admin (automatically set for superusers)

## URL Routes

| URL | View | Description |
|-----|------|-------------|
| `/` | home | Home page |
| `/register/` | register_view | User registration |
| `/login/` | login_view | User login |
| `/logout/` | logout_view | User logout |
| `/dashboard/` | dashboard_view | User dashboard (protected) |
| `/admin/` | Django admin | Admin panel |

## Models

### User Model
```python
class User(AbstractUser):
    role = models.CharField(
        max_length=10,
        choices=[('user', 'User'), ('admin', 'Admin')],
        default='user'
    )
```

**Fields:**
- All default Django User fields (username, email, password, etc.)
- `role`: User role for access control

**Methods:**
- `is_admin_user()`: Check if user has admin role

## Next Steps

### Translation Features (To Be Implemented)
1. **Text Translation:**
   - Text input form
   - Language selection
   - Real-time translation API integration

2. **File Upload:**
   - PDF file upload and processing
   - Text file upload
   - File parsing and translation

3. **Query Resolution:**
   - Student query submission
   - Translation history
   - Saved translations

4. **Additional Features:**
   - Language detection
   - Multiple language support
   - Translation history
   - Export translated documents

## Technologies Used

- **Backend:** Django 5.2.7
- **Database:** SQLite3
- **Authentication:** Django built-in auth with custom User model
- **Frontend:** HTML, CSS (vanilla)
- **Python:** 3.13.1

## Development Notes

- The project uses Django's built-in authentication system
- Custom User model allows for future extensibility
- Role-based access control is ready for implementation
- Admin panel is fully functional for user management
- All passwords are hashed using Django's default PBKDF2 algorithm

## License

This project is for educational purposes.

---

**Created:** October 28, 2025
**Status:** Authentication Complete ✅ | Translation Features Pending ⏳
