import gspread
from google.oauth2.service_account import Credentials
from django.conf import settings
from django.utils import timezone
from .models import ContactForm, AdmissionForm, Event, Student, Teacher
import logging

logger = logging.getLogger(__name__)

class GoogleSheetsService:
    def __init__(self):
        self.scope = settings.GOOGLE_SHEETS_SCOPE
        self.credentials_file = settings.GOOGLE_SHEETS_CREDENTIALS_FILE
        self.spreadsheet_id = settings.GOOGLE_SHEETS_SPREADSHEET_ID
        self.client = None
        
    def authenticate(self):
        """Authenticate with Google Sheets API"""
        try:
            creds = Credentials.from_service_account_file(
                self.credentials_file, 
                scopes=self.scope
            )
            self.client = gspread.authorize(creds)
            return True
        except Exception as e:
            logger.error(f"Google Sheets authentication failed: {e}")
            return False
    
    def get_or_create_worksheet(self, worksheet_name):
        """Get or create a worksheet in the spreadsheet"""
        try:
            if not self.client:
                if not self.authenticate():
                    return None
                    
            spreadsheet = self.client.open_by_key(self.spreadsheet_id)
            try:
                worksheet = spreadsheet.worksheet(worksheet_name)
            except gspread.WorksheetNotFound:
                worksheet = spreadsheet.add_worksheet(title=worksheet_name, rows=1000, cols=20)
            return worksheet
        except Exception as e:
            logger.error(f"Error getting/creating worksheet {worksheet_name}: {e}")
            return None
    
    def sync_contact_forms(self):
        """Sync contact forms to Google Sheets"""
        worksheet = self.get_or_create_worksheet('Contact Forms')
        if not worksheet:
            return False
            
        try:
            # Clear existing data (except header)
            worksheet.clear()
            
            # Add headers
            headers = ['Name', 'Email', 'Phone', 'Subject', 'Message', 'Submitted At', 'Is Read']
            worksheet.append_row(headers)
            
            # Add data
            contact_forms = ContactForm.objects.all().order_by('-submitted_at')
            for form in contact_forms:
                row = [
                    form.name,
                    form.email,
                    form.phone or '',
                    form.subject or '',
                    form.message,
                    form.submitted_at.strftime('%Y-%m-%d %H:%M:%S'),
                    'Yes' if form.is_read else 'No'
                ]
                worksheet.append_row(row)
                
            return True
        except Exception as e:
            logger.error(f"Error syncing contact forms: {e}")
            return False
    
    def sync_admission_forms(self):
        """Sync admission forms to Google Sheets"""
        worksheet = self.get_or_create_worksheet('Admission Forms')
        if not worksheet:
            return False
            
        try:
            # Clear existing data (except header)
            worksheet.clear()
            
            # Add headers
            headers = ['Student Name', 'Parent Name', 'Email', 'Phone', 'Grade Applying', 
                      'Previous School', 'Address', 'Date of Birth', 'Status', 'Submitted At']
            worksheet.append_row(headers)
            
            # Add data
            admission_forms = AdmissionForm.objects.all().order_by('-submitted_at')
            for form in admission_forms:
                row = [
                    form.student_name,
                    form.parent_name,
                    form.email,
                    form.phone,
                    form.grade_applying,
                    form.previous_school or '',
                    form.address,
                    form.date_of_birth.strftime('%Y-%m-%d'),
                    form.get_status_display(),
                    form.submitted_at.strftime('%Y-%m-%d %H:%M:%S')
                ]
                worksheet.append_row(row)
                
            return True
        except Exception as e:
            logger.error(f"Error syncing admission forms: {e}")
            return False
    
    def sync_events(self):
        """Sync events to Google Sheets"""
        worksheet = self.get_or_create_worksheet('Events')
        if not worksheet:
            return False
            
        try:
            # Clear existing data (except header)
            worksheet.clear()
            
            # Add headers
            headers = ['Title', 'Description', 'Date', 'Event Type', 'Location', 'Is Featured', 'Created At']
            worksheet.append_row(headers)
            
            # Add data
            events = Event.objects.all().order_by('-date')
            for event in events:
                row = [
                    event.title,
                    event.description,
                    event.date.strftime('%Y-%m-%d %H:%M:%S'),
                    event.get_event_type_display(),
                    event.location or '',
                    'Yes' if event.is_featured else 'No',
                    event.created_at.strftime('%Y-%m-%d %H:%M:%S')
                ]
                worksheet.append_row(row)
                
            return True
        except Exception as e:
            logger.error(f"Error syncing events: {e}")
            return False
    
    def sync_students(self):
        """Sync students to Google Sheets"""
        worksheet = self.get_or_create_worksheet('Students')
        if not worksheet:
            return False
            
        try:
            # Clear existing data (except header)
            worksheet.clear()
            
            # Add headers
            headers = ['Name', 'Roll Number', 'Grade', 'Date of Birth', 'Parent Name', 'Parent Phone', 'Admission Date']
            worksheet.append_row(headers)
            
            # Add data
            students = Student.objects.all().order_by('roll_number')
            for student in students:
                row = [
                    student.user_profile.user.get_full_name(),
                    student.roll_number,
                    student.grade,
                    student.date_of_birth.strftime('%Y-%m-%d'),
                    student.parent_name or '',
                    student.parent_phone or '',
                    student.admission_date.strftime('%Y-%m-%d')
                ]
                worksheet.append_row(row)
                
            return True
        except Exception as e:
            logger.error(f"Error syncing students: {e}")
            return False
    
    def sync_teachers(self):
        """Sync teachers to Google Sheets"""
        worksheet = self.get_or_create_worksheet('Teachers')
        if not worksheet:
            return False
            
        try:
            # Clear existing data (except header)
            worksheet.clear()
            
            # Add headers
            headers = ['Name', 'Subject', 'Qualification', 'Experience Years', 'Email', 'Phone']
            worksheet.append_row(headers)
            
            # Add data
            teachers = Teacher.objects.all()
            for teacher in teachers:
                row = [
                    teacher.user_profile.user.get_full_name(),
                    teacher.subject,
                    teacher.qualification or '',
                    teacher.experience_years,
                    teacher.user_profile.user.email,
                    teacher.user_profile.phone or ''
                ]
                worksheet.append_row(row)
                
            return True
        except Exception as e:
            logger.error(f"Error syncing teachers: {e}")
            return False
    
    def sync_all_data(self):
        """Sync all data to Google Sheets"""
        results = {
            'contact_forms': self.sync_contact_forms(),
            'admission_forms': self.sync_admission_forms(),
            'events': self.sync_events(),
            'students': self.sync_students(),
            'teachers': self.sync_teachers()
        }
        return results 