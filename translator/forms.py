from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User, Translation, UploadedFile


class UserRegistrationForm(UserCreationForm):
    """
    Form for user registration
    """
    email = forms.EmailField(required=True, help_text='Required. Enter a valid email address.')
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'role')
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set default role to 'user' and hide the role field for regular registration
        self.fields['role'].initial = 'user'
        self.fields['role'].widget = forms.HiddenInput()
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class UserLoginForm(AuthenticationForm):
    """
    Custom login form
    """
    username = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Username', 'class': 'form-control'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Password', 'class': 'form-control'})
    )


class TranslationForm(forms.ModelForm):
    """
    Form for text translation
    """
    LANGUAGE_CHOICES = [
        ('Spanish', 'Spanish'),
        ('French', 'French'),
        ('German', 'German'),
        ('Italian', 'Italian'),
        ('Portuguese', 'Portuguese'),
        ('Chinese', 'Chinese'),
        ('Japanese', 'Japanese'),
        ('Korean', 'Korean'),
        ('Arabic', 'Arabic'),
        ('Russian', 'Russian'),
        ('Hindi', 'Hindi'),
        ('Dutch', 'Dutch'),
        ('Swedish', 'Swedish'),
        ('Turkish', 'Turkish'),
        ('Polish', 'Polish'),
        ('Vietnamese', 'Vietnamese'),
        ('Thai', 'Thai'),
        ('Indonesian', 'Indonesian'),
        ('English', 'English'),
    ]
    
    original_text = forms.CharField(
        widget=forms.Textarea(attrs={
            'placeholder': 'Enter text to translate...',
            'rows': 6,
            'class': 'form-control'
        }),
        help_text='Enter the text you want to translate'
    )
    
    target_language = forms.ChoiceField(
        choices=LANGUAGE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        help_text='Select target language'
    )
    
    class Meta:
        model = Translation
        fields = ['original_text', 'target_language']


class FileUploadForm(forms.ModelForm):
    """
    Form for file upload (PDF and TXT)
    """
    LANGUAGE_CHOICES = [
        ('Spanish', 'Spanish'),
        ('French', 'French'),
        ('German', 'German'),
        ('Italian', 'Italian'),
        ('Portuguese', 'Portuguese'),
        ('Chinese', 'Chinese'),
        ('Japanese', 'Japanese'),
        ('Korean', 'Korean'),
        ('Arabic', 'Arabic'),
        ('Russian', 'Russian'),
        ('Hindi', 'Hindi'),
        ('Dutch', 'Dutch'),
        ('Swedish', 'Swedish'),
        ('Turkish', 'Turkish'),
        ('Polish', 'Polish'),
        ('Vietnamese', 'Vietnamese'),
        ('Thai', 'Thai'),
        ('Indonesian', 'Indonesian'),
        ('English', 'English'),
    ]
    
    file = forms.FileField(
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': '.pdf,.txt'
        }),
        help_text='Upload PDF or TXT file (max 5MB)'
    )
    
    target_language = forms.ChoiceField(
        choices=LANGUAGE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        help_text='Select target language for translation'
    )
    
    class Meta:
        model = UploadedFile
        fields = ['file', 'target_language']


class QueryForm(forms.Form):
    """
    Form for student queries
    """
    query = forms.CharField(
        widget=forms.Textarea(attrs={
            'placeholder': 'Enter your question or query...',
            'rows': 4,
            'class': 'form-control'
        }),
        help_text='Ask a question or describe what you need help with'
    )
    
    context = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Optional: Provide additional context...',
            'rows': 3,
            'class': 'form-control'
        }),
        help_text='Optional: Add any relevant context or background information'
    )
