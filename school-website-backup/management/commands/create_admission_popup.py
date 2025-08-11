from django.core.management.base import BaseCommand
from main.models import AdmissionPopupSettings

class Command(BaseCommand):
    help = 'Create default admission popup settings'

    def handle(self, *args, **options):
        # Create default admission popup settings
        popup_settings, created = AdmissionPopupSettings.objects.get_or_create(
            defaults={
                'is_enabled': True,
                'title': 'Admissions Open!',
                'message': 'Join our school family! Enroll now for the upcoming academic year. Limited seats available.',
                'button_text': 'Apply Now',
                'button_url': '/admissions/',
                'delay_seconds': 3,
                'show_duration': 10,
                'background_color': '#024',
                'text_color': '#FFFFFF',
                'button_color': '#FFD700',
                'button_text_color': '#024'
            }
        )
        
        if created:
            self.stdout.write(
                self.style.SUCCESS('Created default admission popup settings')
            )
        else:
            self.stdout.write(
                self.style.WARNING('Admission popup settings already exist')
            )
        
        self.stdout.write(
            self.style.SUCCESS(f'Admission popup is {"enabled" if popup_settings.is_enabled else "disabled"}')
        )
