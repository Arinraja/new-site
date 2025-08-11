from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    # Public pages
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('admissions/', views.admissions, name='admissions'),
    path('courses/', views.courses, name='courses'),
    path('gallery/', views.gallery, name='gallery'),
    
    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/student/', views.register_student, name='register_student'),
    path('register/teacher/', views.register_teacher, name='register_teacher'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Admin management
    path('admin/manage-events/', views.manage_events, name='manage_events'),
    path('admin/manage-forms/', views.manage_forms, name='manage_forms'),
    path('admin/mark-contact-read/<int:contact_id>/', views.mark_contact_read, name='mark_contact_read'),
    path('admin/update-admission-status/<int:admission_id>/', views.update_admission_status, name='update_admission_status'),
    path('admin/sync-google-sheets/', views.sync_google_sheets, name='sync_google_sheets'),
    
    # API endpoints
    path('api/events/', views.get_events_json, name='get_events_json'),
    path('search-events/', views.search_events, name='search_events'),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
