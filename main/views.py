from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from django.utils import timezone
from django.db.models import Q
from .forms import (
    ContactFormForm, AdmissionFormForm, StudentRegistrationForm, 
    TeacherRegistrationForm, CustomAuthenticationForm
)
from .models import (
    ContactForm, AdmissionForm, Event, Student, Teacher, 
    UserProfile, SiteSettings, Gallery, Course, ContactMessage, EventSettings, CourseSettings, AdmissionPopupSettings
)
from .services import GoogleSheetsService
import json

def is_administrator(user):
    """Check if user is an administrator"""
    return user.is_authenticated and hasattr(user, 'userprofile') and user.userprofile.user_type == 'administrator'

def is_student(user):
    """Check if user is a student"""
    return user.is_authenticated and hasattr(user, 'userprofile') and user.userprofile.user_type == 'student'

def is_teacher(user):
    """Check if user is a teacher"""
    return user.is_authenticated and hasattr(user, 'userprofile') and user.userprofile.user_type == 'teacher'

def index(request):
    """Home page with events and site settings"""
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    
    # Get event settings
    try:
        event_settings = EventSettings.objects.first()
    except:
        event_settings = None
    
    # Get admission popup settings
    try:
        admission_popup = AdmissionPopupSettings.objects.first()
    except:
        admission_popup = None
    
    # Get events based on settings
    hero_events = []
    upcoming_events = []
    featured_events = []
    
    if event_settings and event_settings.hero_section_enabled:
        # Get active events that should show in hero
        hero_events = Event.objects.filter(
            is_active=True,
            show_in_hero=True
        ).order_by('display_order', 'date')
        
        if event_settings.max_events_display:
            hero_events = hero_events[:event_settings.max_events_display]
    
    # Get upcoming events for other sections
    upcoming_events = Event.objects.filter(
        date__gte=timezone.now(),
        is_active=True
    ).order_by('date')[:6]
    
    # Get featured events
    featured_events = Event.objects.filter(
        is_featured=True,
        is_active=True
    ).order_by('date')[:3]
    
    # Get courses
    courses = Course.objects.filter(is_active=True)[:6]
    
    # Get gallery images
    gallery_images = Gallery.objects.all()[:8]
    
    context = {
        'site_settings': site_settings,
        'event_settings': event_settings,
        'admission_popup': admission_popup,
        'hero_events': hero_events,
        'upcoming_events': upcoming_events,
        'featured_events': featured_events,
        'courses': courses,
        'gallery_images': gallery_images,
    }
    return render(request, 'index.html', context)

def about(request):
    """About page"""
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    
    teachers = Teacher.objects.all()[:6]
    
    context = {
        'site_settings': site_settings,
        'teachers': teachers,
    }
    return render(request, 'about.html', context)

def admissions(request):
    """Admissions page with form"""
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    
    success = False
    if request.method == 'POST':
        form = AdmissionFormForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Admission form submitted successfully! We will contact you soon.')
            success = True
            # Redirect to show success message
            context = {
                'site_settings': site_settings,
                'form': AdmissionFormForm(), # Re-initialize form for fresh display
                'success': success,
            }
            return render(request, 'admissions.html', context)
    else:
        form = AdmissionFormForm()
    
    context = {
        'site_settings': site_settings,
        'form': form,
        'success': success,
    }
    return render(request, 'admissions.html', context)

def courses(request):
    """Courses page with backend controls"""
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    
    try:
        course_settings = CourseSettings.objects.first()
    except:
        course_settings = None
    
    # Check if courses page is enabled
    if course_settings and not course_settings.enable_courses_page:
        return redirect('index')
    
    # Get courses based on settings
    courses_list = Course.objects.filter(
        is_active=True,
        show_on_website=True
    ).order_by('display_order', 'name')
    
    # Apply max courses limit
    if course_settings and course_settings.max_courses_display:
        courses_list = courses_list[:course_settings.max_courses_display]
    
    # Get featured courses if enabled
    featured_courses = []
    if course_settings and course_settings.show_featured_courses:
        featured_courses = courses_list.filter(is_featured=True)
    
    # Get categories for filtering - these come directly from the model
    categories = Course.COURSE_CATEGORIES
    
    # Handle search
    search_query = request.GET.get('search', '')
    if search_query and course_settings and course_settings.enable_course_search:
        courses_list = courses_list.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(prerequisites__icontains=search_query)
        )
    
    # Handle category filtering
    category_filter = request.GET.get('category', '')
    if category_filter and course_settings and course_settings.enable_course_filtering:
        courses_list = courses_list.filter(category=category_filter)
    
    context = {
        'site_settings': site_settings,
        'course_settings': course_settings,
        'courses': courses_list,
        'featured_courses': featured_courses,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter,
    }
    return render(request, 'courses.html', context)

def gallery(request):
    """Gallery page with pagination for better performance"""
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    
    # Add pagination to improve performance
    from django.core.paginator import Paginator
    from django.core.paginator import EmptyPage, PageNotAnInteger
    
    gallery_images_list = Gallery.objects.all().order_by('-uploaded_at')
    paginator = Paginator(gallery_images_list, 12)  # Show 12 images per page
    
    page = request.GET.get('page')
    try:
        gallery_images = paginator.page(page)
    except PageNotAnInteger:
        gallery_images = paginator.page(1)
    except EmptyPage:
        gallery_images = paginator.page(paginator.num_pages)
    
    context = {
        'site_settings': site_settings,
        'gallery_images': gallery_images,
    }
    return render(request, 'gallery.html', context)

def contact(request):
    """Contact page with form"""
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    success = False
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                phone=phone,
                subject=subject,
                message=message
            )
            messages.success(request, 'Message sent successfully! We will get back to you soon.')
            success = True
    context = {
        'site_settings': site_settings,
        'success': success,
    }
    return render(request, 'contact.html', context)

def login_view(request):
    """Login page"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.get_full_name()}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = CustomAuthenticationForm()
    
    context = {
        'form': form,
    }
    return render(request, 'login.html', context)

def logout_view(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('index')

def register_student(request):
    """Student registration"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Student account created successfully!')
            return redirect('dashboard')
    else:
        form = StudentRegistrationForm()
    
    context = {
        'form': form,
        'user_type': 'student',
    }
    return render(request, 'register.html', context)

def register_teacher(request):
    """Teacher registration"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = TeacherRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Teacher account created successfully!')
            return redirect('dashboard')
    else:
        form = TeacherRegistrationForm()
    
    context = {
        'form': form,
        'user_type': 'teacher',
    }
    return render(request, 'register.html', context)

@login_required
def dashboard(request):
    """User dashboard"""
    user_profile = request.user.userprofile
    
    if user_profile.user_type == 'student':
        return student_dashboard(request)
    elif user_profile.user_type == 'teacher':
        return teacher_dashboard(request)
    elif user_profile.user_type == 'administrator':
        return admin_dashboard(request)
    else:
        return redirect('index')

def student_dashboard(request):
    """Student dashboard"""
    try:
        student = Student.objects.get(user_profile__user=request.user)
    except Student.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('index')
    
    # Get upcoming events
    upcoming_events = Event.objects.filter(
        date__gte=timezone.now()
    ).order_by('date')[:5]
    
    context = {
        'student': student,
        'upcoming_events': upcoming_events,
    }
    return render(request, 'dashboard/student_dashboard.html', context)

def teacher_dashboard(request):
    """Teacher dashboard"""
    try:
        teacher = Teacher.objects.get(user_profile__user=request.user)
    except Teacher.DoesNotExist:
        messages.error(request, 'Teacher profile not found.')
        return redirect('index')
    
    # Get teacher's courses
    courses = Course.objects.filter(teacher=teacher)
    
    # Get upcoming events
    upcoming_events = Event.objects.filter(
        date__gte=timezone.now()
    ).order_by('date')[:5]
    
    context = {
        'teacher': teacher,
        'courses': courses,
        'upcoming_events': upcoming_events,
    }
    return render(request, 'dashboard/teacher_dashboard.html', context)

@user_passes_test(is_administrator)
def admin_dashboard(request):
    """Administrator dashboard"""
    # Get statistics
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_courses = Course.objects.count()
    total_events = Event.objects.count()
    pending_admissions = AdmissionForm.objects.filter(status='pending').count()
    unread_contacts = ContactForm.objects.filter(is_read=False).count()
    
    # Get recent data
    recent_contacts = ContactForm.objects.all()[:5]
    recent_admissions = AdmissionForm.objects.all()[:5]
    upcoming_events = Event.objects.filter(
        date__gte=timezone.now()
    ).order_by('date')[:5]
    
    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_courses': total_courses,
        'total_events': total_events,
        'pending_admissions': pending_admissions,
        'unread_contacts': unread_contacts,
        'recent_contacts': recent_contacts,
        'recent_admissions': recent_admissions,
        'upcoming_events': upcoming_events,
    }
    return render(request, 'dashboard/admin_dashboard.html', context)

@user_passes_test(is_administrator)
def manage_events(request):
    """Manage events"""
    if request.method == 'POST':
        # Handle event creation/editing
        event_id = request.POST.get('event_id')
        if event_id:
            event = get_object_or_404(Event, id=event_id)
        else:
            event = Event()
        
        event.title = request.POST.get('title')
        event.description = request.POST.get('description')
        event.date = request.POST.get('date')
        event.location = request.POST.get('location')
        event.event_type = request.POST.get('event_type')
        event.is_featured = request.POST.get('is_featured') == 'on'
        
        if 'image' in request.FILES:
            event.image = request.FILES['image']
        
        event.save()
        messages.success(request, 'Event saved successfully!')
        return redirect('manage_events')
    
    events = Event.objects.all().order_by('-date')
    context = {
        'events': events,
    }
    return render(request, 'admin/manage_events.html', context)

@user_passes_test(is_administrator)
def manage_forms(request):
    """Manage contact and admission forms"""
    contact_forms = ContactForm.objects.all().order_by('-submitted_at')
    admission_forms = AdmissionForm.objects.all().order_by('-submitted_at')
    
    context = {
        'contact_forms': contact_forms,
        'admission_forms': admission_forms,
    }
    return render(request, 'admin/manage_forms.html', context)

@user_passes_test(is_administrator)
def mark_contact_read(request, contact_id):
    """Mark contact form as read"""
    contact = get_object_or_404(ContactForm, id=contact_id)
    contact.is_read = True
    contact.save()
    messages.success(request, 'Contact marked as read.')
    return redirect('manage_forms')

@user_passes_test(is_administrator)
def update_admission_status(request, admission_id):
    """Update admission form status"""
    admission = get_object_or_404(AdmissionForm, id=admission_id)
    status = request.POST.get('status')
    if status in ['pending', 'approved', 'rejected']:
        admission.status = status
        admission.save()
        messages.success(request, f'Admission status updated to {status}.')
    return redirect('manage_forms')

@user_passes_test(is_administrator)
def sync_google_sheets(request):
    """Sync data to Google Sheets"""
    try:
        sheets_service = GoogleSheetsService()
        results = sheets_service.sync_all_data()
        
        success_count = sum(1 for result in results.values() if result)
        total_count = len(results)
        
        if success_count == total_count:
            messages.success(request, 'All data synced to Google Sheets successfully!')
        else:
            messages.warning(request, f'{success_count}/{total_count} data types synced successfully.')
        
    except Exception as e:
        messages.error(request, f'Error syncing to Google Sheets: {str(e)}')
    
    return redirect('admin_dashboard')

def get_events_json(request):
    """API endpoint for events"""
    events = Event.objects.all().order_by('-date')
    events_data = []
    
    for event in events:
        events_data.append({
            'id': event.id,
            'title': event.title,
            'description': event.description,
            'date': event.date.isoformat(),
            'location': event.location,
            'event_type': event.event_type,
            'is_featured': event.is_featured,
        })
    
    return JsonResponse({'events': events_data})

def search_events(request):
    """Search events"""
    query = request.GET.get('q', '')
    if query:
        events = Event.objects.filter(
            Q(title__icontains=query) | 
            Q(description__icontains=query) |
            Q(location__icontains=query)
        ).order_by('-date')
    else:
        events = Event.objects.all().order_by('-date')
    
    context = {
        'events': events,
        'query': query,
    }
    return render(request, 'search_events.html', context)
