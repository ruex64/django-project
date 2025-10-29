# Quick Start Guide

## Starting the Application

1. **Activate Virtual Environment:**
   ```bash
   .venv\Scripts\activate
   ```

2. **Run the Server:**
   ```bash
   python manage.py runserver
   ```

3. **Open Browser:**
   Navigate to http://127.0.0.1:8000/

## User Accounts

### Existing Admin Account
- **Username:** admin
- **Password:** (password set during creation)
- **Role:** Admin
- **Access:** Full admin panel + dashboard

### Creating New Users

#### Option 1: Register via Website
1. Go to http://127.0.0.1:8000/register/
2. Fill in the registration form
3. New users get "User" role by default

#### Option 2: Create Admin via Command
```bash
python manage.py create_admin <username> <email> <password>
```

#### Option 3: Create via Django Shell
```bash
python manage.py shell
```
```python
from translator.models import User

# Create regular user
user = User.objects.create_user(
    username='john',
    email='john@example.com',
    password='password123',
    role='user'
)

# Create admin user
admin = User.objects.create_user(
    username='admin2',
    email='admin2@example.com',
    password='password123',
    role='admin',
    is_staff=True,
    is_superuser=True
)
```

## Common Tasks

### View All Users (Django Admin)
1. Go to http://127.0.0.1:8000/admin/
2. Login with admin credentials
3. Click on "Users" under "TRANSLATOR" section

### Change User Role
1. Login to admin panel
2. Click on "Users"
3. Select a user
4. Change the "Role" field
5. Click "Save"

### Reset Database (Fresh Start)
```bash
del db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## Project Commands

### Database Operations
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Create admin user (custom command)
python manage.py create_admin username email password
```

### Server Operations
```bash
# Run development server
python manage.py runserver

# Run on specific port
python manage.py runserver 8080

# Run on all interfaces
python manage.py runserver 0.0.0.0:8000
```

### Django Shell
```bash
# Open Django shell
python manage.py shell

# Example: Query users
from translator.models import User
users = User.objects.all()
for user in users:
    print(f"{user.username} - {user.role}")
```

## URL Endpoints

| Endpoint | Description | Login Required |
|----------|-------------|----------------|
| `/` | Home page | No |
| `/register/` | User registration | No |
| `/login/` | User login | No |
| `/logout/` | User logout | Yes |
| `/dashboard/` | User dashboard | Yes |
| `/admin/` | Admin panel | Yes (Admin/Staff) |

## Troubleshooting

### Issue: Port Already in Use
```bash
# Use different port
python manage.py runserver 8080
```

### Issue: Can't Login
1. Check if user exists in admin panel
2. Try resetting password in admin panel
3. Check if user is active

### Issue: Templates Not Found
```bash
# Verify app is in INSTALLED_APPS
# Check settings.py: 'translator' should be listed
```

### Issue: Static Files Not Loading
```bash
# Collect static files
python manage.py collectstatic
```

## Development Workflow

1. **Make Changes to Models:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

2. **Test Changes:**
   - Run server
   - Test in browser
   - Check admin panel

3. **Add New Views:**
   - Update `views.py`
   - Update `urls.py`
   - Create templates
   - Test functionality

## Tips

- Always activate virtual environment before running commands
- Keep the server running while developing (auto-reloads on file changes)
- Use admin panel to quickly test user management
- Check terminal for error messages
- Use browser dev tools to debug frontend issues

## Support

For issues or questions, check:
- README.md for full documentation
- SETUP_COMPLETE.md for feature status
- Django documentation: https://docs.djangoproject.com/

---

**Happy Coding!** 🚀
