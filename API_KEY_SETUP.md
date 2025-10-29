# 🔑 How to Add Your Gemini API Key

## Quick Setup (2 minutes)

### Step 1: Get Your API Key

1. Visit **Google AI Studio**: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click the **"Create API Key"** button
4. Copy the generated API key (it looks like: `AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXX`)

### Step 2: Add to Environment File

1. Open the `.env` file in the project root directory:
   ```
   D:\Code files\Language Agnostic Bot\.env
   ```

2. Replace the empty value with your API key:
   ```env
   GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXX
   ```

3. Save the file

### Step 3: Test It!

1. Make sure the server is running:
   ```bash
   python manage.py runserver
   ```

2. Visit: http://127.0.0.1:8000/

3. Login and try translating something!

## ✅ That's It!

Your application is now ready to use with AI-powered translation!

## 🧪 Test Translation

Try translating this:
- **Text**: "Hello, how are you?"
- **Language**: Spanish
- **Expected**: "Hola, ¿cómo estás?"

## 🔒 Security Notes

- ✅ The `.env` file is already in `.gitignore`
- ✅ Your API key will NOT be committed to git
- ✅ Never share your API key publicly

## ❓ Troubleshooting

### "GEMINI_API_KEY is not set"
**Solution**: Make sure you saved the `.env` file after adding the key

### "API key invalid"
**Solution**: 
- Check that you copied the full API key
- Verify the key is active at https://makersuite.google.com/app/apikey
- Make sure there are no extra spaces

### Translation not working
**Solution**:
- Check your internet connection
- Verify the API key is correct
- Check if you've exceeded the free tier limits

## 📊 Free Tier Limits

- **60 requests per minute**
- **1500 requests per day**
- **Free forever** (as of October 2025)

## 🎉 Enjoy!

You now have a fully functional AI-powered translation bot!

---

**Need Help?** Check `SETUP_GUIDE.md` for detailed instructions.
