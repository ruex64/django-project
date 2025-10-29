from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm, TranslationForm, FileUploadForm, QueryForm
from .models import Translation, UploadedFile
from .gemini_utils import translate_text, resolve_query
from .file_utils import extract_text_from_pdf, extract_text_from_txt, validate_file, get_file_type

# Create your views here.

def home(request):
    """
    Home page view
    """
    return render(request, 'translator/home.html')


def register_view(request):
    """
    User registration view
    """
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            print(f"✅ [REGISTER SUCCESS] User '{user.username}' registered successfully!")
            print(f"   - Email: {user.email}")
            print(f"   - Role: {user.role}")
            messages.success(request, f'Account created successfully for {user.username}! You can now log in.')
            return redirect('login')
        else:
            print(f"❌ [REGISTER ERROR] Registration failed!")
            for field, errors in form.errors.items():
                for error in errors:
                    print(f"   - {field}: {error}")
            messages.error(request, 'Registration failed. Please check the errors below.')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'translator/register.html', {'form': form})


def login_view(request):
    """
    User login view
    """
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                print(f"✅ [LOGIN SUCCESS] User '{username}' logged in successfully!")
                print(f"   - Role: {user.role}")
                print(f"   - Email: {user.email}")
                messages.success(request, f'Welcome back, {username}!')
                return redirect('dashboard')
            else:
                print(f"❌ [LOGIN ERROR] Authentication failed for username: {username}")
                print(f"   - Reason: Invalid credentials")
                messages.error(request, 'Invalid username or password.')
        else:
            print(f"❌ [LOGIN ERROR] Form validation failed!")
            for field, errors in form.errors.items():
                for error in errors:
                    print(f"   - {field}: {error}")
            messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    
    return render(request, 'translator/login.html', {'form': form})


@login_required
def logout_view(request):
    """
    User logout view
    """
    username = request.user.username
    logout(request)
    print(f"ℹ️  [LOGOUT] User '{username}' logged out successfully")
    messages.info(request, 'You have been logged out successfully.')
    return redirect('login')


@login_required
def dashboard_view(request):
    """
    User dashboard view (only accessible to logged-in users)
    """
    # Get recent translations and files
    recent_translations = Translation.objects.filter(user=request.user)[:5]
    recent_files = UploadedFile.objects.filter(user=request.user)[:5]
    
    context = {
        'user': request.user,
        'recent_translations': recent_translations,
        'recent_files': recent_files,
    }
    return render(request, 'translator/dashboard.html', context)


@login_required
def translate_text_view(request):
    """
    Text translation view
    """
    if request.method == 'POST':
        form = TranslationForm(request.POST)
        if form.is_valid():
            translation = form.save(commit=False)
            translation.user = request.user
            
            # Translate using Gemini API
            original_text = form.cleaned_data['original_text']
            target_language = form.cleaned_data['target_language']
            
            print(f"🌐 [TRANSLATION] User '{request.user.username}' translating text to {target_language}")
            print(f"   - Original text: {original_text[:50]}...")
            
            translated_text = translate_text(original_text, target_language)
            translation.translated_text = translated_text
            translation.save()
            
            print(f"✅ [TRANSLATION SUCCESS] Text translated successfully!")
            print(f"   - Translation ID: {translation.pk}")
            
            messages.success(request, 'Translation completed successfully!')
            return redirect('translation_detail', pk=translation.pk)
        else:
            print(f"❌ [TRANSLATION ERROR] Form validation failed!")
            for field, errors in form.errors.items():
                for error in errors:
                    print(f"   - {field}: {error}")
    else:
        form = TranslationForm()
    
    return render(request, 'translator/translate_text.html', {'form': form})


@login_required
def upload_file_view(request):
    """
    File upload and translation view
    """
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.save(commit=False)
            uploaded_file.user = request.user
            
            file = request.FILES['file']
            uploaded_file.original_filename = file.name
            
            print(f"📤 [FILE UPLOAD] User '{request.user.username}' uploading file: {file.name}")
            print(f"   - File size: {file.size} bytes")
            
            # Validate file
            is_valid, error_message = validate_file(file)
            if not is_valid:
                print(f"❌ [FILE UPLOAD ERROR] Validation failed: {error_message}")
                messages.error(request, error_message)
                return render(request, 'translator/upload_file.html', {'form': form})
            
            # Determine file type
            file_type = get_file_type(file.name)
            uploaded_file.file_type = file_type
            print(f"   - File type: {file_type.upper()}")
            
            # Extract text from file
            if file_type == 'pdf':
                extracted_text = extract_text_from_pdf(file)
            elif file_type == 'txt':
                extracted_text = extract_text_from_txt(file)
            else:
                print(f"❌ [FILE UPLOAD ERROR] Unsupported file type: {file_type}")
                messages.error(request, 'Unsupported file type')
                return render(request, 'translator/upload_file.html', {'form': form})
            
            uploaded_file.extracted_text = extracted_text
            print(f"   - Extracted text length: {len(extracted_text)} characters")
            
            # Translate extracted text
            target_language = form.cleaned_data['target_language']
            uploaded_file.target_language = target_language
            
            if extracted_text and not extracted_text.startswith('Error'):
                print(f"🌐 [FILE TRANSLATION] Translating to {target_language}")
                translated_text = translate_text(extracted_text, target_language)
                uploaded_file.translated_text = translated_text
                print(f"✅ [FILE UPLOAD SUCCESS] File processed and translated!")
            else:
                print(f"⚠️  [FILE UPLOAD WARNING] Text extraction failed or empty")
            
            uploaded_file.save()
            print(f"   - File ID: {uploaded_file.pk}")
            
            messages.success(request, f'File "{file.name}" uploaded and processed successfully!')
            return redirect('file_detail', pk=uploaded_file.pk)
        else:
            print(f"❌ [FILE UPLOAD ERROR] Form validation failed!")
            for field, errors in form.errors.items():
                for error in errors:
                    print(f"   - {field}: {error}")
    else:
        form = FileUploadForm()
    
    return render(request, 'translator/upload_file.html', {'form': form})


@login_required
def query_view(request):
    """
    Student query resolution view
    """
    response = None
    
    if request.method == 'POST':
        form = QueryForm(request.POST)
        if form.is_valid():
            query = form.cleaned_data['query']
            context = form.cleaned_data.get('context', '')
            
            print(f"❓ [QUERY] User '{request.user.username}' asking query")
            print(f"   - Query: {query[:100]}...")
            if context:
                print(f"   - Context provided: Yes ({len(context)} chars)")
            
            # Get response from Gemini
            response = resolve_query(query, context)
            
            if response and not response.startswith('Error'):
                print(f"✅ [QUERY SUCCESS] Response generated successfully!")
                print(f"   - Response length: {len(response)} characters")
            else:
                print(f"❌ [QUERY ERROR] Failed to generate response")
                print(f"   - Error: {response}")
        else:
            print(f"❌ [QUERY ERROR] Form validation failed!")
            for field, errors in form.errors.items():
                for error in errors:
                    print(f"   - {field}: {error}")
    else:
        form = QueryForm()
    
    return render(request, 'translator/query.html', {'form': form, 'response': response})


@login_required
def translation_detail(request, pk):
    """
    View translation details
    """
    translation = get_object_or_404(Translation, pk=pk, user=request.user)
    return render(request, 'translator/translation_detail.html', {'translation': translation})


@login_required
def file_detail(request, pk):
    """
    View uploaded file details
    """
    uploaded_file = get_object_or_404(UploadedFile, pk=pk, user=request.user)
    return render(request, 'translator/file_detail.html', {'file': uploaded_file})


@login_required
def translation_history(request):
    """
    View translation history
    """
    translations = Translation.objects.filter(user=request.user)
    return render(request, 'translator/translation_history.html', {'translations': translations})


@login_required
def file_history(request):
    """
    View uploaded files history
    """
    files = UploadedFile.objects.filter(user=request.user)
    return render(request, 'translator/file_history.html', {'files': files})
