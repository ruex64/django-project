from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

# Create your models here.

class User(AbstractUser):
    """
    Custom User model with role-based authentication
    Roles: 'user' (default) and 'admin'
    """
    ROLE_CHOICES = (
        ('user', 'User'),
        ('admin', 'Admin'),
    )
    
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='user',
        help_text='User role for access control'
    )
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    def is_admin_user(self):
        """Check if user has admin role"""
        return self.role == 'admin'


class Translation(models.Model):
    """
    Model to store translation history
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='translations')
    original_text = models.TextField(help_text='Original text to translate')
    translated_text = models.TextField(help_text='Translated text', blank=True)
    source_language = models.CharField(max_length=50, default='auto', help_text='Source language')
    target_language = models.CharField(max_length=50, help_text='Target language')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Translation'
        verbose_name_plural = 'Translations'
    
    def __str__(self):
        return f"Translation by {self.user.username} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"


class UploadedFile(models.Model):
    """
    Model to store uploaded files (PDF and TXT)
    """
    FILE_TYPE_CHOICES = (
        ('pdf', 'PDF'),
        ('txt', 'Text'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uploaded_files')
    file = models.FileField(upload_to='uploads/%Y/%m/%d/', help_text='Uploaded file')
    file_type = models.CharField(max_length=10, choices=FILE_TYPE_CHOICES)
    original_filename = models.CharField(max_length=255)
    extracted_text = models.TextField(blank=True, help_text='Extracted text from file')
    translated_text = models.TextField(blank=True, help_text='Translated text')
    source_language = models.CharField(max_length=50, default='auto')
    target_language = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Uploaded File'
        verbose_name_plural = 'Uploaded Files'
    
    def __str__(self):
        return f"{self.original_filename} - {self.user.username}"
    
    def get_file_size(self):
        """Return file size in human-readable format"""
        size = self.file.size
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"
