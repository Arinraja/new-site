from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from ckeditor.fields import RichTextField
from colorfield.fields import ColorField

class UserProfile(models.Model):
    USER_TYPES = [
        ('student', 'Student'),
        ('administrator', 'Administrator'),
        ('teacher', 'Teacher'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=20, choices=USER_TYPES, default='student')
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.get_user_type_display()}"

class Student(models.Model):
    user_profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=20, unique=True)
    grade = models.CharField(max_length=10)
    date_of_birth = models.DateField()
    parent_name = models.CharField(max_length=100, blank=True, null=True)
    parent_phone = models.CharField(max_length=15, blank=True, null=True)
    admission_date = models.DateField(default=timezone.now)
    
    def __str__(self):
        return f"{self.user_profile.user.get_full_name()} ({self.roll_number})"

class Teacher(models.Model):
    user_profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    qualification = models.CharField(max_length=200, blank=True, null=True)
    experience_years = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return f"{self.user_profile.user.get_full_name()} - {self.subject}"

class Course(models.Model):
    COURSE_CATEGORIES = [
        ('academic', 'Academic'),
        ('sports', 'Sports'),
        ('arts', 'Arts & Music'),
        ('technology', 'Technology'),
        ('language', 'Language'),
        ('extracurricular', 'Extracurricular'),
    ]
    
    name = models.CharField(max_length=100)
    description = RichTextField()
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True)
    duration = models.CharField(max_length=50, blank=True, null=True)
    fee = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    category = models.CharField(max_length=20, choices=COURSE_CATEGORIES, default='academic')
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False, help_text="Show this course prominently")
    show_on_website = models.BooleanField(default=True, help_text="Display this course on the website")
    display_order = models.PositiveIntegerField(default=0, help_text="Order in which courses are displayed")
    image = models.ImageField(upload_to='courses/', blank=True, null=True)
    max_students = models.PositiveIntegerField(blank=True, null=True, help_text="Maximum number of students allowed")
    prerequisites = models.TextField(blank=True, null=True, help_text="Any prerequisites for this course")
    syllabus = RichTextField(blank=True, null=True, help_text="Detailed course syllabus")
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['display_order', 'name']
    
    def __str__(self):
        return self.name
    
    @property
    def is_full(self):
        """Check if course is at maximum capacity"""
        if self.max_students:
            return self.student_set.count() >= self.max_students
        return False
    
    @property
    def available_seats(self):
        """Get number of available seats"""
        if self.max_students:
            return max(0, self.max_students - self.student_set.count())
        return None

class Event(models.Model):
    EVENT_TYPES = [
        ('upcoming', 'Upcoming'),
        ('past', 'Past'),
        ('ongoing', 'Ongoing'),
    ]
    
    ANIMATION_SPEEDS = [
        ('slow', 'Slow'),
        ('normal', 'Normal'),
        ('fast', 'Fast'),
    ]
    
    title = models.CharField(max_length=200)
    description = RichTextField()
    date = models.DateTimeField()
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES, default='upcoming')
    location = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    
    # Animation and display settings
    show_in_hero = models.BooleanField(default=True, help_text="Show this event in the hero section")
    animation_speed = models.CharField(max_length=10, choices=ANIMATION_SPEEDS, default='normal', help_text="Animation speed for this event")
    is_active = models.BooleanField(default=True, help_text="Enable/disable this event")
    display_order = models.PositiveIntegerField(default=0, help_text="Order in which events are displayed (lower numbers first)")
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return self.title
    
    @property
    def is_upcoming(self):
        return self.date > timezone.now()
    
    @property
    def is_past(self):
        return self.date < timezone.now()

class ContactForm(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True, null=True)
    subject = models.CharField(max_length=200, blank=True, null=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(default=timezone.now)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-submitted_at']
    
    def __str__(self):
        return f"{self.name} - {self.subject}"

class AdmissionForm(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    student_name = models.CharField(max_length=100)
    parent_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    grade_applying = models.CharField(max_length=10)
    previous_school = models.CharField(max_length=200, blank=True, null=True)
    address = models.TextField()
    date_of_birth = models.DateField()
    additional_info = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    submitted_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-submitted_at']
    
    def __str__(self):
        return f"{self.student_name} - {self.grade_applying}"

class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100, default="M.N.R.I. High School")
    site_description = models.TextField(blank=True, null=True)
    logo = models.ImageField(upload_to='site/', blank=True, null=True)
    primary_color = ColorField(default='#024')
    secondary_color = ColorField(default='#FFD700')
    contact_email = models.EmailField(blank=True, null=True)
    contact_phone = models.CharField(max_length=15, blank=True, null=True)
    contact_address = models.TextField(blank=True, null=True)
    facebook_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    youtube_url = models.URLField(blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "Site Settings"
    
    def __str__(self):
        return "Site Settings"
    
    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        if not self.pk and SiteSettings.objects.exists():
            return
        super().save(*args, **kwargs)

class EventSettings(models.Model):
    """Global settings for event display and animation"""
    enable_hero_animation = models.BooleanField(default=True, help_text="Enable auto-scrolling animation in hero section")
    animation_direction = models.CharField(
        max_length=10, 
        choices=[('up', 'Up'), ('down', 'Down')], 
        default='up',
        help_text="Direction of animation"
    )
    auto_scroll_speed = models.CharField(
        max_length=10,
        choices=[('slow', 'Slow'), ('normal', 'Normal'), ('fast', 'Fast')],
        default='normal',
        help_text="Auto-scroll speed"
    )
    show_ongoing_events = models.BooleanField(default=True, help_text="Show ongoing events in hero section")
    show_upcoming_events = models.BooleanField(default=True, help_text="Show upcoming events in hero section")
    max_events_display = models.PositiveIntegerField(default=6, help_text="Maximum number of events to display in hero section")
    hero_section_enabled = models.BooleanField(default=True, help_text="Enable/disable the events hero section")
    
    class Meta:
        verbose_name_plural = "Event Settings"
    
    def __str__(self):
        return "Event Settings"
    
    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        if not self.pk and EventSettings.objects.exists():
            return
        super().save(*args, **kwargs)

class CourseSettings(models.Model):
    """Global settings for course display and management"""
    enable_courses_page = models.BooleanField(default=True, help_text="Enable/disable the courses page")
    show_featured_courses = models.BooleanField(default=True, help_text="Show featured courses prominently")
    show_course_fees = models.BooleanField(default=True, help_text="Display course fees on the website")
    show_course_capacity = models.BooleanField(default=True, help_text="Show course capacity and availability")
    max_courses_display = models.PositiveIntegerField(default=12, help_text="Maximum number of courses to display")
    enable_course_filtering = models.BooleanField(default=True, help_text="Enable course filtering by category")
    enable_course_search = models.BooleanField(default=True, help_text="Enable course search functionality")
    
    class Meta:
        verbose_name_plural = "Course Settings"
    
    def __str__(self):
        return "Course Settings"
    
    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        if not self.pk and CourseSettings.objects.exists():
            return
        super().save(*args, **kwargs)

class Gallery(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=50, blank=True, null=True)
    uploaded_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name_plural = "Gallery"
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.subject}"

class AdmissionPopupSettings(models.Model):
    """Settings for the admission popup card"""
    is_enabled = models.BooleanField(default=True, help_text="Enable/disable the admission popup")
    title = models.CharField(max_length=200, default="Admissions Open!", help_text="Popup title")
    message = models.TextField(default="Join our school family! Enroll now for the upcoming academic year.", help_text="Popup message")
    button_text = models.CharField(max_length=50, default="Apply Now", help_text="Button text")
    button_url = models.CharField(max_length=200, default="/admissions/", help_text="Button link URL")
    delay_seconds = models.PositiveIntegerField(default=3, help_text="Delay before popup appears (seconds)")
    show_duration = models.PositiveIntegerField(default=10, help_text="How long to show popup (seconds, 0 = until closed)")
    background_color = ColorField(default='#024', help_text="Popup background color")
    text_color = ColorField(default='#FFFFFF', help_text="Popup text color")
    button_color = ColorField(default='#FFD700', help_text="Button background color")
    button_text_color = ColorField(default='#024', help_text="Button text color")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Admission Popup Settings"
    
    def __str__(self):
        return f"Admission Popup Settings (Enabled: {self.is_enabled})"
    
    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        if not self.pk and AdmissionPopupSettings.objects.exists():
            return
        super().save(*args, **kwargs)
