from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # Translation features
    path('translate/', views.translate_text_view, name='translate_text'),
    path('upload/', views.upload_file_view, name='upload_file'),
    path('query/', views.query_view, name='query'),
    
    # History and details
    path('translation/<int:pk>/', views.translation_detail, name='translation_detail'),
    path('file/<int:pk>/', views.file_detail, name='file_detail'),
    path('history/translations/', views.translation_history, name='translation_history'),
    path('history/files/', views.file_history, name='file_history'),
]
