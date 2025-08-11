from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import (
    Student, Teacher, Course, Event, ContactForm, AdmissionForm, 
    UserProfile, SiteSettings, Gallery, ContactMessage, EventSettings, CourseSettings, AdmissionPopupSettings
)

# Apply custom styling to all ModelAdmins
class CustomAdmin(admin.ModelAdmin):
    class Media:
        css = {
            'all': ('css/custom_admin.css',)
        }

@admin.register(UserProfile)
class UserProfileAdmin(CustomAdmin):
    list_display = ('user', 'user_type', 'phone', 'get_full_name')
    list_filter = ('user_type',)
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'user__email')
    list_per_page = 20
    
    def get_full_name(self, obj):
        return obj.user.get_full_name()
    get_full_name.short_description = 'Full Name'

@admin.register(Student)
class StudentAdmin(CustomAdmin):
    list_display = ('get_name', 'roll_number', 'grade', 'get_email', 'admission_date')
    search_fields = ('user_profile__user__first_name', 'user_profile__user__last_name', 'roll_number')
    list_filter = ('grade', 'admission_date')
    ordering = ('roll_number',)
    list_per_page = 20
    
    def get_name(self, obj):
        return obj.user_profile.user.get_full_name()
    get_name.short_description = 'Name'
    
    def get_email(self, obj):
        return obj.user_profile.user.email
    get_email.short_description = 'Email'

@admin.register(Teacher)
class TeacherAdmin(CustomAdmin):
    list_display = ('get_name', 'subject', 'qualification', 'experience_years', 'get_email')
    search_fields = ('user_profile__user__first_name', 'user_profile__user__last_name', 'subject')
    list_filter = ('subject', 'experience_years')
    list_per_page = 20
    
    def get_name(self, obj):
        return obj.user_profile.user.get_full_name()
    get_name.short_description = 'Name'
    
    def get_email(self, obj):
        return obj.user_profile.user.email
    get_email.short_description = 'Email'

@admin.register(Course)
class CourseAdmin(CustomAdmin):
    list_display = ('name', 'category', 'get_teacher', 'duration', 'fee', 'is_active', 'is_featured', 'show_on_website', 'display_order')
    search_fields = ('name', 'description', 'prerequisites')
    list_filter = ('category', 'is_active', 'is_featured', 'show_on_website', 'teacher', 'created_at')
    list_editable = ('is_active', 'is_featured', 'show_on_website', 'display_order')
    list_per_page = 20
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'category', 'image')
        }),
        ('Course Details', {
            'fields': ('teacher', 'duration', 'fee', 'max_students', 'prerequisites', 'syllabus')
        }),
        ('Display Settings', {
            'fields': ('is_active', 'is_featured', 'show_on_website', 'display_order')
        }),
    )
    
    actions = ['activate_courses', 'deactivate_courses', 'feature_courses', 'unfeature_courses', 'show_on_website', 'hide_from_website']
    
    def get_teacher(self, obj):
        if obj.teacher:
            return obj.teacher.user_profile.user.get_full_name()
        return 'Not Assigned'
    get_teacher.short_description = 'Teacher'
    
    def activate_courses(self, request, queryset):
        queryset.update(is_active=True)
        self.message_user(request, f'{queryset.count()} courses activated.')
    activate_courses.short_description = 'Activate selected courses'
    
    def deactivate_courses(self, request, queryset):
        queryset.update(is_active=False)
        self.message_user(request, f'{queryset.count()} courses deactivated.')
    deactivate_courses.short_description = 'Deactivate selected courses'
    
    def feature_courses(self, request, queryset):
        queryset.update(is_featured=True)
        self.message_user(request, f'{queryset.count()} courses featured.')
    feature_courses.short_description = 'Feature selected courses'
    
    def unfeature_courses(self, request, queryset):
        queryset.update(is_featured=False)
        self.message_user(request, f'{queryset.count()} courses unfeatured.')
    unfeature_courses.short_description = 'Unfeature selected courses'
    
    def show_on_website(self, request, queryset):
        queryset.update(show_on_website=True)
        self.message_user(request, f'{queryset.count()} courses shown on website.')
    show_on_website.short_description = 'Show selected courses on website'
    
    def hide_from_website(self, request, queryset):
        queryset.update(show_on_website=False)
        self.message_user(request, f'{queryset.count()} courses hidden from website.')
    hide_from_website.short_description = 'Hide selected courses from website'

@admin.register(Event)
class EventAdmin(CustomAdmin):
    list_display = ('title', 'date', 'event_type', 'location', 'is_featured', 'is_active', 'show_in_hero', 'display_order')
    search_fields = ('title', 'description', 'location')
    list_filter = ('event_type', 'is_featured', 'is_active', 'show_in_hero', 'animation_speed', 'date', 'created_at')
    list_editable = ('is_active', 'show_in_hero', 'display_order')
    list_per_page = 20
    date_hierarchy = 'date'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'date', 'event_type', 'location', 'image')
        }),
        ('Display Settings', {
            'fields': ('is_featured', 'is_active', 'show_in_hero', 'display_order', 'animation_speed')
        }),
    )
    
    actions = ['activate_events', 'deactivate_events', 'show_in_hero', 'hide_from_hero']
    
    def activate_events(self, request, queryset):
        queryset.update(is_active=True)
        self.message_user(request, f'{queryset.count()} events activated.')
    activate_events.short_description = 'Activate selected events'
    
    def deactivate_events(self, request, queryset):
        queryset.update(is_active=False)
        self.message_user(request, f'{queryset.count()} events deactivated.')
    deactivate_events.short_description = 'Deactivate selected events'
    
    def show_in_hero(self, request, queryset):
        queryset.update(show_in_hero=True)
        self.message_user(request, f'{queryset.count()} events will show in hero section.')
    show_in_hero.short_description = 'Show selected events in hero'
    
    def hide_from_hero(self, request, queryset):
        queryset.update(show_in_hero=False)
        self.message_user(request, f'{queryset.count()} events will be hidden from hero section.')
    hide_from_hero.short_description = 'Hide selected events from hero'

@admin.register(ContactForm)
class ContactFormAdmin(CustomAdmin):
    list_display = ('name', 'email', 'subject', 'submitted_at', 'is_read', 'get_message_preview')
    search_fields = ('name', 'email', 'subject', 'message')
    list_filter = ('is_read', 'submitted_at')
    readonly_fields = ('submitted_at',)
    list_per_page = 20
    date_hierarchy = 'submitted_at'
    
    def get_message_preview(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message
    get_message_preview.short_description = 'Message Preview'
    
    actions = ['mark_as_read', 'mark_as_unread']
    
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
        self.message_user(request, f'{queryset.count()} contact forms marked as read.')
    mark_as_read.short_description = 'Mark selected contacts as read'
    
    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False)
        self.message_user(request, f'{queryset.count()} contact forms marked as unread.')
    mark_as_unread.short_description = 'Mark selected contacts as unread'

@admin.register(AdmissionForm)
class AdmissionFormAdmin(CustomAdmin):
    list_display = ('student_name', 'parent_name', 'email', 'grade_applying', 'status', 'submitted_at')
    search_fields = ('student_name', 'parent_name', 'email', 'grade_applying')
    list_filter = ('status', 'grade_applying', 'submitted_at')
    readonly_fields = ('submitted_at',)
    list_per_page = 20
    date_hierarchy = 'submitted_at'
    
    actions = ['approve_admissions', 'reject_admissions']
    
    def approve_admissions(self, request, queryset):
        queryset.update(status='approved')
        self.message_user(request, f'{queryset.count()} admission forms approved.')
    approve_admissions.short_description = 'Approve selected admissions'
    
    def reject_admissions(self, request, queryset):
        queryset.update(status='rejected')
        self.message_user(request, f'{queryset.count()} admission forms rejected.')
    reject_admissions.short_description = 'Reject selected admissions'

@admin.register(SiteSettings)
class SiteSettingsAdmin(CustomAdmin):
    list_display = ('site_name', 'contact_email', 'contact_phone')
    fieldsets = (
        ('Basic Settings', {
            'fields': ('site_name', 'site_description', 'logo')
        }),
        ('Colors', {
            'fields': ('primary_color', 'secondary_color')
        }),
        ('Contact Information', {
            'fields': ('contact_email', 'contact_phone', 'contact_address')
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'twitter_url', 'instagram_url', 'youtube_url')
        }),
    )
    
    def has_add_permission(self, request):
        # Only allow one instance
        return not SiteSettings.objects.exists()

@admin.register(Gallery)
class GalleryAdmin(CustomAdmin):
    list_display = ('title', 'category', 'get_image_preview', 'uploaded_at')
    search_fields = ('title', 'description', 'category')
    list_filter = ('category', 'uploaded_at')
    list_per_page = 20
    date_hierarchy = 'uploaded_at'
    
    def get_image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-width: 100px; max-height: 100px;" />', obj.image.url)
        return 'No Image'
    get_image_preview.short_description = 'Image Preview'

@admin.register(EventSettings)
class EventSettingsAdmin(CustomAdmin):
    list_display = ('hero_section_enabled', 'enable_hero_animation', 'animation_direction', 'auto_scroll_speed', 'max_events_display')
    
    fieldsets = (
        ('Hero Section Settings', {
            'fields': ('hero_section_enabled', 'enable_hero_animation', 'animation_direction', 'auto_scroll_speed')
        }),
        ('Event Display Settings', {
            'fields': ('show_ongoing_events', 'show_upcoming_events', 'max_events_display')
        }),
    )
    
    def has_add_permission(self, request):
        # Only allow one instance
        return not EventSettings.objects.exists()

@admin.register(CourseSettings)
class CourseSettingsAdmin(CustomAdmin):
    list_display = ('enable_courses_page', 'show_featured_courses', 'show_course_fees', 'show_course_capacity', 'max_courses_display')
    
    fieldsets = (
        ('Page Settings', {
            'fields': ('enable_courses_page', 'max_courses_display')
        }),
        ('Display Options', {
            'fields': ('show_featured_courses', 'show_course_fees', 'show_course_capacity')
        }),
        ('Functionality', {
            'fields': ('enable_course_filtering', 'enable_course_search')
        }),
    )
    
    def has_add_permission(self, request):
        # Only allow one instance
        return not CourseSettings.objects.exists()

@admin.register(AdmissionPopupSettings)
class AdmissionPopupSettingsAdmin(CustomAdmin):
    list_display = ('is_enabled', 'title', 'delay_seconds', 'show_duration', 'updated_at')
    list_display_links = ('title',)
    list_editable = ('is_enabled',)
    
    fieldsets = (
        ('Basic Settings', {
            'fields': ('is_enabled', 'title', 'message', 'button_text', 'button_url')
        }),
        ('Timing Settings', {
            'fields': ('delay_seconds', 'show_duration')
        }),
        ('Appearance Settings', {
            'fields': ('background_color', 'text_color', 'button_color', 'button_text_color')
        }),
    )
    
    def has_add_permission(self, request):
        # Only allow one instance
        return not AdmissionPopupSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Don't allow deletion of the only instance
        return False

admin.site.register(ContactMessage)
