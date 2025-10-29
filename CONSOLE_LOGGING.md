# Console Logging Guide

## Overview

The application now includes comprehensive console logging to help you debug and monitor all authentication, translation, and file processing activities.

## What Gets Logged

### 1. User Registration ✅
```
✅ [REGISTER SUCCESS] User 'john_doe' registered successfully!
   - Email: john@example.com
   - Role: user
```

**On Error:**
```
❌ [REGISTER ERROR] Registration failed!
   - username: This username is already taken
   - password2: The two password fields didn't match
```

### 2. User Login ✅
```
✅ [LOGIN SUCCESS] User 'john_doe' logged in successfully!
   - Role: user
   - Email: john@example.com
```

**On Error:**
```
❌ [LOGIN ERROR] Authentication failed for username: john_doe
   - Reason: Invalid credentials
```

**Or:**
```
❌ [LOGIN ERROR] Form validation failed!
   - username: This field is required
   - password: This field is required
```

### 3. User Logout ℹ️
```
ℹ️  [LOGOUT] User 'john_doe' logged out successfully
```

### 4. Text Translation 🌐
```
🌐 [TRANSLATION] User 'john_doe' translating text to Spanish
   - Original text: Hello, how are you?...
✅ [GEMINI CONFIG] API configured successfully
   [GEMINI API] Sending translation request...
   [GEMINI API] Response received successfully
✅ [TRANSLATION SUCCESS] Text translated successfully!
   - Translation ID: 1
```

**On Error:**
```
❌ [TRANSLATION ERROR] Form validation failed!
   - original_text: This field is required
```

### 5. File Upload 📤
```
📤 [FILE UPLOAD] User 'john_doe' uploading file: document.pdf
   - File size: 245760 bytes
   - File type: PDF
   [PDF EXTRACTION] Starting PDF text extraction...
   [PDF EXTRACTION] Pages found: 5
   [PDF EXTRACTION] Extracted page 1/5
   [PDF EXTRACTION] Extracted page 2/5
   [PDF EXTRACTION] Extracted page 3/5
   [PDF EXTRACTION] Extracted page 4/5
   [PDF EXTRACTION] Extracted page 5/5
   [PDF EXTRACTION] Total text extracted: 1523 characters
   - Extracted text length: 1523 characters
🌐 [FILE TRANSLATION] Translating to Spanish
✅ [GEMINI CONFIG] API configured successfully
   [GEMINI API] Sending translation request...
   [GEMINI API] Response received successfully
✅ [FILE UPLOAD SUCCESS] File processed and translated!
   - File ID: 1
```

**On Error:**
```
❌ [FILE UPLOAD ERROR] Validation failed: File size exceeds 5MB limit
```

**Or:**
```
❌ [PDF EXTRACTION ERROR] Error extracting text from PDF: Invalid PDF file
   - Exception type: PdfReadError
```

### 6. Query Resolution ❓
```
❓ [QUERY] User 'john_doe' asking query
   - Query: What is photosynthesis?...
   - Context provided: Yes (150 chars)
✅ [GEMINI CONFIG] API configured successfully
   [GEMINI API] Sending query request...
   [GEMINI API] Response received successfully
✅ [QUERY SUCCESS] Response generated successfully!
   - Response length: 450 characters
```

**On Error:**
```
❌ [QUERY ERROR] Failed to generate response
   - Error: Error processing query: API quota exceeded
```

### 7. Gemini API Errors ❌
```
❌ [GEMINI CONFIG ERROR] GEMINI_API_KEY is not set in environment variables
   - Please add your API key to the .env file
   - Get your key from: https://makersuite.google.com/app/apikey
```

**Or:**
```
❌ [GEMINI API ERROR] Translation error: Invalid API key
   - Exception type: InvalidAPIKeyError
```

## How to View Logs

### During Development

1. **Run the server:**
   ```bash
   python manage.py runserver
   ```

2. **Watch the console** while using the application
   - All activities will be logged in real-time
   - Errors will be shown with ❌ symbol
   - Success will be shown with ✅ symbol

### Log Symbols

| Symbol | Meaning |
|--------|---------|
| ✅ | Success |
| ❌ | Error |
| ℹ️ | Information |
| 🌐 | Translation |
| 📤 | File Upload |
| ❓ | Query |
| ⚠️ | Warning |

## Common Error Messages

### Authentication Errors

**"username: This field is required"**
- User didn't enter username
- Check registration/login form

**"password2: The two password fields didn't match"**
- Password confirmation doesn't match
- User needs to re-enter passwords

**"username: This username is already taken"**
- Username already exists in database
- User needs to choose different username

### Translation Errors

**"GEMINI_API_KEY is not set"**
- API key missing from `.env` file
- Add key to `.env`: `GEMINI_API_KEY=your_key_here`

**"Translation error: Invalid API key"**
- API key is incorrect or expired
- Get new key from Google AI Studio

**"Translation error: API quota exceeded"**
- Free tier limit reached
- Wait for quota reset or upgrade plan

### File Upload Errors

**"File size exceeds 5MB limit"**
- Uploaded file too large
- Compress file or split into smaller files

**"Only PDF and TXT files are allowed"**
- Invalid file type
- Convert file to PDF or TXT format

**"Error extracting text from PDF: Invalid PDF file"**
- PDF is corrupted or image-based
- Try different PDF or convert to text

**"Could not decode text file"**
- Text file encoding not supported
- Save file as UTF-8 encoding

## Debugging Tips

### 1. Registration Issues
Look for:
```
❌ [REGISTER ERROR] Registration failed!
```
Check the field errors listed below this message.

### 2. Login Issues
Look for:
```
❌ [LOGIN ERROR] Authentication failed
```
Verify username exists and password is correct.

### 3. Translation Issues
Look for:
```
❌ [GEMINI CONFIG ERROR]
```
or
```
❌ [GEMINI API ERROR]
```
Check API key configuration and internet connection.

### 4. File Upload Issues
Look for:
```
❌ [FILE UPLOAD ERROR]
```
or
```
❌ [PDF EXTRACTION ERROR]
```
Check file size, type, and content validity.

## Production Considerations

For production deployment, you should:

1. **Use proper logging framework:**
   ```python
   import logging
   logger = logging.getLogger(__name__)
   logger.info("User logged in")
   ```

2. **Configure logging in settings.py:**
   ```python
   LOGGING = {
       'version': 1,
       'disable_existing_loggers': False,
       'handlers': {
           'file': {
               'level': 'INFO',
               'class': 'logging.FileHandler',
               'filename': 'app.log',
           },
       },
       'loggers': {
           'translator': {
               'handlers': ['file'],
               'level': 'INFO',
               'propagate': True,
           },
       },
   }
   ```

3. **Remove or reduce print statements** (they're for development only)

4. **Use log levels appropriately:**
   - DEBUG: Detailed information
   - INFO: General information
   - WARNING: Warning messages
   - ERROR: Error messages
   - CRITICAL: Critical errors

## Example Console Output

Here's what you'll see when a user registers, logs in, and translates text:

```
[29/Oct/2025 14:30:15] "GET /register/ HTTP/1.1" 200 6437
[29/Oct/2025 14:30:45] "POST /register/ HTTP/1.1" 302 0
✅ [REGISTER SUCCESS] User 'student1' registered successfully!
   - Email: student1@example.com
   - Role: user

[29/Oct/2025 14:30:50] "GET /login/ HTTP/1.1" 200 5860
[29/Oct/2025 14:31:00] "POST /login/ HTTP/1.1" 302 0
✅ [LOGIN SUCCESS] User 'student1' logged in successfully!
   - Role: user
   - Email: student1@example.com

[29/Oct/2025 14:31:10] "GET /translate/ HTTP/1.1" 200 7234
[29/Oct/2025 14:31:30] "POST /translate/ HTTP/1.1" 302 0
🌐 [TRANSLATION] User 'student1' translating text to Spanish
   - Original text: Hello, how are you?...
✅ [GEMINI CONFIG] API configured successfully
   [GEMINI API] Sending translation request...
   [GEMINI API] Response received successfully
✅ [TRANSLATION SUCCESS] Text translated successfully!
   - Translation ID: 1
```

## Benefits

1. **Easy Debugging**: Quickly identify issues
2. **User Activity Tracking**: Monitor what users are doing
3. **API Monitoring**: Track Gemini API calls and errors
4. **Performance Insights**: See how long operations take
5. **Error Detection**: Catch and fix bugs faster

## Summary

The console logging feature provides real-time visibility into:
- ✅ User authentication (register, login, logout)
- ✅ Translation operations
- ✅ File uploads and processing
- ✅ Query resolutions
- ✅ API interactions
- ✅ Errors and exceptions

All logs use emoji symbols for quick visual scanning and include relevant details to help with debugging.

---

**Tip**: Keep your console window visible while developing to monitor all activities in real-time!
