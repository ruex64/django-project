from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Translation, UploadedFile

# Register your models here.

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Custom User Admin with role field
    """
    # Fields to display in the admin list view
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active', 'is_superuser')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)
    
    # Fields to display in the edit form
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Role', {'fields': ('role',)}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    # Fields to display when adding a new user
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'role'),
        }),
    )


@admin.register(Translation)
class TranslationAdmin(admin.ModelAdmin):
    """
    Admin interface for Translation model
    """
    list_display = ('user', 'source_language', 'target_language', 'created_at', 'get_preview')
    list_filter = ('source_language', 'target_language', 'created_at')
    search_fields = ('user__username', 'original_text', 'translated_text')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'created_at'
    
    def get_preview(self, obj):
        """Show preview of original text"""
        return obj.original_text[:50] + '...' if len(obj.original_text) > 50 else obj.original_text
    get_preview.short_description = 'Text Preview'


@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):
    """
    Admin interface for UploadedFile model
    """
    list_display = ('original_filename', 'user', 'file_type', 'get_file_size', 'created_at')
    list_filter = ('file_type', 'created_at')
    search_fields = ('original_filename', 'user__username', 'extracted_text')
    readonly_fields = ('created_at', 'get_file_size')
    date_hierarchy = 'created_at'
