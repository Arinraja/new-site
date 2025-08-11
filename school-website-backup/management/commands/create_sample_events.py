from django.core.management.base import BaseCommand
from main.models import Event, EventSettings
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help = 'Create sample events for testing'

    def handle(self, *args, **options):
        # Create EventSettings if it doesn't exist
        event_settings, created = EventSettings.objects.get_or_create()
        if created:
            self.stdout.write(
                self.style.SUCCESS('Created default EventSettings')
            )

        # Create sample events
        sample_events = [
            {
                'title': 'Annual Sports Day',
                'description': 'Join us for our annual sports day featuring various athletic competitions, team sports, and individual events. Students from all grades will participate in track and field events, team sports, and fun activities.',
                'date': timezone.now() + timedelta(days=15),
                'event_type': 'upcoming',
                'location': 'School Sports Ground',
                'is_featured': True,
                'show_in_hero': True,
                'animation_speed': 'normal',
                'display_order': 1
            },
            {
                'title': 'Science Fair 2024',
                'description': 'Students showcase their innovative science projects and experiments. This year\'s theme focuses on sustainable technology and environmental conservation.',
                'date': timezone.now() + timedelta(days=30),
                'event_type': 'upcoming',
                'location': 'School Auditorium',
                'is_featured': True,
                'show_in_hero': True,
                'animation_speed': 'normal',
                'display_order': 2
            },
            {
                'title': 'Parent-Teacher Meeting',
                'description': 'Quarterly parent-teacher meeting to discuss student progress, academic performance, and upcoming school activities.',
                'date': timezone.now() + timedelta(days=7),
                'event_type': 'upcoming',
                'location': 'School Conference Room',
                'is_featured': False,
                'show_in_hero': True,
                'animation_speed': 'slow',
                'display_order': 3
            },
            {
                'title': 'Music Concert',
                'description': 'Annual music concert featuring performances by our talented students. Classical, contemporary, and traditional music will be performed.',
                'date': timezone.now() + timedelta(days=45),
                'event_type': 'upcoming',
                'location': 'School Auditorium',
                'is_featured': True,
                'show_in_hero': True,
                'animation_speed': 'fast',
                'display_order': 4
            },
            {
                'title': 'Career Counseling Session',
                'description': 'Professional career counselors will guide students on career choices, college applications, and future planning.',
                'date': timezone.now() + timedelta(days=20),
                'event_type': 'upcoming',
                'location': 'School Library',
                'is_featured': False,
                'show_in_hero': True,
                'animation_speed': 'normal',
                'display_order': 5
            },
            {
                'title': 'Art Exhibition',
                'description': 'Student art exhibition showcasing paintings, sculptures, digital art, and creative projects from our art classes.',
                'date': timezone.now() + timedelta(days=25),
                'event_type': 'upcoming',
                'location': 'School Art Gallery',
                'is_featured': True,
                'show_in_hero': True,
                'animation_speed': 'slow',
                'display_order': 6
            },
            {
                'title': 'Debate Competition',
                'description': 'Inter-school debate competition on current topics. Students will showcase their public speaking and critical thinking skills.',
                'date': timezone.now() + timedelta(days=12),
                'event_type': 'upcoming',
                'location': 'School Auditorium',
                'is_featured': False,
                'show_in_hero': True,
                'animation_speed': 'normal',
                'display_order': 7
            },
            {
                'title': 'Technology Workshop',
                'description': 'Hands-on technology workshop covering programming, robotics, and digital skills for the modern world.',
                'date': timezone.now() + timedelta(days=35),
                'event_type': 'upcoming',
                'location': 'Computer Lab',
                'is_featured': True,
                'show_in_hero': True,
                'animation_speed': 'fast',
                'display_order': 8
            }
        ]

        created_count = 0
        for event_data in sample_events:
            # Check if event already exists
            if not Event.objects.filter(title=event_data['title']).exists():
                event = Event.objects.create(**event_data)
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created event: {event.title} ({event.get_event_type_display()})')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Event already exists: {event_data["title"]}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} sample events')
        ) 