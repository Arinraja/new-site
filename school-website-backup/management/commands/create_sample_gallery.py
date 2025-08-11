from django.core.management.base import BaseCommand
from main.models import Gallery
from django.utils import timezone

class Command(BaseCommand):
    help = 'Create sample gallery images for testing'

    def handle(self, *args, **options):
        # Sample gallery data
        sample_images = [
            {
                'title': 'School Building',
                'description': 'Our beautiful school building with modern architecture',
                'category': 'facilities',
            },
            {
                'title': 'Science Lab',
                'description': 'Students conducting experiments in our well-equipped science laboratory',
                'category': 'facilities',
            },
            {
                'title': 'Computer Lab',
                'description': 'Students learning computer skills in our modern computer lab',
                'category': 'facilities',
            },
            {
                'title': 'Library',
                'description': 'Our extensive library with thousands of books and study spaces',
                'category': 'facilities',
            },
            {
                'title': 'Sports Day',
                'description': 'Annual sports day celebration with various athletic events',
                'category': 'events',
            },
            {
                'title': 'Cultural Festival',
                'description': 'Students performing traditional and modern cultural programs',
                'category': 'events',
            },
            {
                'title': 'Science Fair',
                'description': 'Students showcasing their innovative science projects',
                'category': 'events',
            },
            {
                'title': 'Art Exhibition',
                'description': 'Student artwork displayed in our annual art exhibition',
                'category': 'events',
            },
            {
                'title': 'Classroom Activities',
                'description': 'Students engaged in interactive learning activities',
                'category': 'activities',
            },
            {
                'title': 'Group Study',
                'description': 'Students collaborating in group study sessions',
                'category': 'activities',
            },
            {
                'title': 'Teacher Training',
                'description': 'Our teachers participating in professional development workshops',
                'category': 'activities',
            },
            {
                'title': 'Parent Meeting',
                'description': 'Regular parent-teacher meetings for student progress discussion',
                'category': 'activities',
            },
            {
                'title': 'School Ground',
                'description': 'Our spacious playground for outdoor activities and sports',
                'category': 'facilities',
            },
            {
                'title': 'Cafeteria',
                'description': 'Students enjoying healthy meals in our school cafeteria',
                'category': 'facilities',
            },
            {
                'title': 'Music Room',
                'description': 'Students learning music and instruments in our dedicated music room',
                'category': 'facilities',
            },
            {
                'title': 'Math Competition',
                'description': 'Students participating in inter-school mathematics competition',
                'category': 'events',
            },
            {
                'title': 'Debate Club',
                'description': 'Students developing public speaking and critical thinking skills',
                'category': 'activities',
            },
            {
                'title': 'Environmental Club',
                'description': 'Students working on environmental conservation projects',
                'category': 'activities',
            },
            {
                'title': 'School Assembly',
                'description': 'Daily morning assembly with prayers and announcements',
                'category': 'activities',
            },
            {
                'title': 'Award Ceremony',
                'description': 'Annual award ceremony recognizing student achievements',
                'category': 'events',
            }
        ]

        created_count = 0
        for image_data in sample_images:
            # Check if image already exists
            if not Gallery.objects.filter(title=image_data['title']).exists():
                # Create a placeholder image URL (in real scenario, you'd upload actual images)
                gallery_item = Gallery.objects.create(
                    title=image_data['title'],
                    description=image_data['description'],
                    category=image_data['category'],
                    uploaded_at=timezone.now()
                )
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created gallery item: {gallery_item.title}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} sample gallery items')
        )
        
        if created_count == 0:
            self.stdout.write(
                self.style.WARNING('No new gallery items created. They may already exist.')
            ) 