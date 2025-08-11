from django.core.management.base import BaseCommand
from main.models import Course, Teacher, UserProfile, User
from decimal import Decimal

class Command(BaseCommand):
    help = 'Create sample courses for testing'

    def handle(self, *args, **options):
        # Create sample courses for each category
        sample_courses = [
            {
                'name': 'Mathematics Fundamentals',
                'description': 'Comprehensive mathematics course covering algebra, geometry, and calculus.',
                'category': 'academic',
                'duration': '1 Year',
                'fee': Decimal('5000.00'),
                'is_featured': True,
                'max_students': 30,
                'prerequisites': 'Basic arithmetic knowledge',
                'syllabus': 'Algebra, Geometry, Calculus, Statistics'
            },
            {
                'name': 'Basketball Training',
                'description': 'Professional basketball training for all skill levels.',
                'category': 'sports',
                'duration': '6 Months',
                'fee': Decimal('3000.00'),
                'is_featured': True,
                'max_students': 25,
                'prerequisites': 'No prerequisites required',
                'syllabus': 'Basic skills, Advanced techniques, Team play, Fitness training'
            },
            {
                'name': 'Music & Arts',
                'description': 'Creative arts and music program for artistic development.',
                'category': 'arts',
                'duration': '1 Year',
                'fee': Decimal('4000.00'),
                'is_featured': False,
                'max_students': 20,
                'prerequisites': 'Interest in arts and music',
                'syllabus': 'Drawing, Painting, Music theory, Instrument training'
            },
            {
                'name': 'Computer Programming',
                'description': 'Learn programming languages and software development.',
                'category': 'technology',
                'duration': '1 Year',
                'fee': Decimal('6000.00'),
                'is_featured': True,
                'max_students': 15,
                'prerequisites': 'Basic computer knowledge',
                'syllabus': 'Python, JavaScript, Web Development, Database Management'
            },
            {
                'name': 'English Language',
                'description': 'Advanced English language and literature course.',
                'category': 'language',
                'duration': '1 Year',
                'fee': Decimal('3500.00'),
                'is_featured': False,
                'max_students': 25,
                'prerequisites': 'Basic English knowledge',
                'syllabus': 'Grammar, Literature, Writing, Communication skills'
            },
            {
                'name': 'Debate Club',
                'description': 'Develop public speaking and critical thinking skills.',
                'category': 'extracurricular',
                'duration': '6 Months',
                'fee': Decimal('2000.00'),
                'is_featured': False,
                'max_students': 20,
                'prerequisites': 'Interest in public speaking',
                'syllabus': 'Public speaking, Debate techniques, Critical thinking, Research skills'
            },
            {
                'name': 'Science Lab',
                'description': 'Hands-on science experiments and laboratory work.',
                'category': 'academic',
                'duration': '1 Year',
                'fee': Decimal('4500.00'),
                'is_featured': False,
                'max_students': 18,
                'prerequisites': 'Basic science knowledge',
                'syllabus': 'Physics, Chemistry, Biology, Laboratory safety'
            },
            {
                'name': 'Football Academy',
                'description': 'Professional football training and team building.',
                'category': 'sports',
                'duration': '1 Year',
                'fee': Decimal('3500.00'),
                'is_featured': False,
                'max_students': 30,
                'prerequisites': 'No prerequisites required',
                'syllabus': 'Basic skills, Tactics, Team coordination, Physical fitness'
            }
        ]

        created_count = 0
        for course_data in sample_courses:
            # Check if course already exists
            if not Course.objects.filter(name=course_data['name']).exists():
                course = Course.objects.create(**course_data)
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created course: {course.name} ({course.get_category_display()})')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Course already exists: {course_data["name"]}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} sample courses')
        ) 