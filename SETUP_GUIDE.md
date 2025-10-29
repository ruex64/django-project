# Setup Guide - Language Translation Bot with Gemini AI

## Prerequisites
- Python 3.13+
- Virtual environment (already created)
- Gemini API Key (from Google AI Studio)

## Step 1: Get Gemini API Key

1. Visit **Google AI Studio**: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key

## Step 2: Configure Environment Variables

1. Open the `.env` file in the project root
2. Add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

**Important**: Never commit the `.env` file to git (it's already in `.gitignore`)

## Step 3: Install Dependencies

Dependencies are already installed, but if needed:

```bash
.venv\Scripts\activate
pip install -r requirements.txt
```

## Step 4: Run Migrations

Migrations have been applied, but if you need to run them again:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Step 5: Create Superuser (if needed)

A superuser has been created with username `admin`. To create another:

```bash
python manage.py createsuperuser
```

Or use the custom command:

```bash
python manage.py create_admin <username> <email> <password>
```

## Step 6: Start the Server

```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

## Application Features

### For All Users:
1. **Register/Login**: Create an account or log in
2. **Text Translation**: 
   - Go to Dashboard → Translate Text
   - Enter text and select target language
   - View translated result with history

3. **File Upload**:
   - Go to Dashboard → Upload File
   - Select PDF or TXT file (max 5MB)
   - Choose target language
   - View extracted and translated text

4. **Query Resolution**:
   - Go to Dashboard → Ask Query
   - Enter your question
   - Optionally provide context
   - Get AI-powered response

5. **History**:
   - View Translation History
   - View File Upload History

### For Admin Users:
- Access Django Admin Panel at `/admin/`
- Manage all users
- View all translations and files
- Assign user roles

## Testing the Application

### Test Text Translation:
1. Login to your account
2. Click "Translate Text" from dashboard
3. Enter: "Hello, how are you?"
4. Select target language: Spanish
5. Click "Translate"
6. View result

### Test File Upload:
1. Create a sample TXT file with some text
2. Click "Upload File" from dashboard
3. Select the file
4. Choose target language
5. Click "Upload & Translate"
6. View extracted and translated content

### Test Query:
1. Click "Ask Query" from dashboard
2. Enter: "What is photosynthesis?"
3. Optionally add context
4. Click "Get Answer"
5. View AI response

## Troubleshooting

### Issue: "GEMINI_API_KEY is not set"
**Solution**: Make sure you've added your API key to the `.env` file

### Issue: Translation not working
**Solutions**:
- Verify your API key is correct
- Check your internet connection
- Ensure you haven't exceeded API quota

### Issue: File upload fails
**Solutions**:
- Check file size (must be under 5MB)
- Ensure file is PDF or TXT format
- Verify file is not corrupted

### Issue: PDF text extraction fails
**Solutions**:
- Some PDFs are image-based and can't be extracted
- Try converting PDF to text first
- Use a text-based PDF

## API Limits

### Gemini API (Free Tier):
- 60 requests per minute
- 1500 requests per day
- Rate limits may apply

**Tip**: For production use, consider upgrading to a paid plan.

## Security Notes

1. **Never share your API key**
2. **Never commit `.env` file**
3. **Change SECRET_KEY in production**
4. **Use environment variables for sensitive data**
5. **Enable HTTPS in production**

## File Structure

```
Language Agnostic Bot/
├── .env                        # Environment variables (API keys)
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
├── manage.py                  # Django management script
├── db.sqlite3                 # SQLite database
├── requirements.txt           # Python dependencies
│
├── language_bot/              # Django project settings
│   ├── settings.py           # Project configuration
│   ├── urls.py               # Main URL routing
│   └── ...
│
├── translator/                # Main application
│   ├── models.py             # User, Translation, UploadedFile models
│   ├── views.py              # All view functions
│   ├── forms.py              # Forms for translation, upload, query
│   ├── admin.py              # Admin panel configuration
│   ├── urls.py               # App URL routing
│   ├── gemini_utils.py       # Gemini API integration
│   ├── file_utils.py         # File processing utilities
│   │
│   ├── templates/translator/ # HTML templates
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── dashboard.html
│   │   ├── translate_text.html
│   │   ├── upload_file.html
│   │   ├── query.html
│   │   └── ...
│   │
│   └── management/commands/  # Custom Django commands
│       └── create_admin.py
│
└── media/                     # Uploaded files (created automatically)
    └── uploads/
```

## Development Workflow

### Making Changes to Models:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Running the Application:
```bash
python manage.py runserver
```

### Creating Admin Users:
```bash
python manage.py create_admin username email password
```

### Viewing Logs:
- Check terminal output for errors
- Check Django admin for database entries

## Production Deployment

Before deploying to production:

1. Set `DEBUG = False` in settings.py
2. Add your domain to `ALLOWED_HOSTS`
3. Use a production database (PostgreSQL recommended)
4. Set up proper static file serving
5. Use environment variables for all secrets
6. Enable HTTPS
7. Set up proper logging
8. Configure file upload limits
9. Set up backup system
10. Monitor API usage

## Support & Resources

- **Django Documentation**: https://docs.djangoproject.com/
- **Gemini API Docs**: https://ai.google.dev/docs
- **PyPDF2 Documentation**: https://pypdf2.readthedocs.io/

## License

This project is for educational purposes.

---

**Last Updated**: October 29, 2025
**Status**: ✅ Fully Functional with Gemini AI Integration
