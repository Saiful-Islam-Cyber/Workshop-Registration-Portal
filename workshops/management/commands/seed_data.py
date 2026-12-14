from datetime import date, timedelta
from django.core.management.base import BaseCommand
from workshops.models import Workshop, Registration


class Command(BaseCommand):
    help = 'Populates the database with sample workshops and registrations for demonstration.'

    def handle(self, *args, **kwargs):
        today = date.today()

        workshops_data = [
            {
                'workshop_code': 'PY101',
                'title': 'Python Fundamentals for Beginners',
                'description': 'Learn Python syntax, data structures, functions, and file handling from scratch.',
                'duration': '4 weeks',
                'venue': 'Room 302, Tech Campus',
                'scheduled_date': today + timedelta(days=10),
                'registration_open': True,
            },
            {
                'workshop_code': 'PY201',
                'title': 'Python Web Development with Django',
                'description': 'Build database-driven web applications using Django models, views, templates, and forms.',
                'duration': '6 weeks',
                'venue': 'Online',
                'scheduled_date': today + timedelta(days=15),
                'registration_open': True,
            },
            {
                'workshop_code': 'PY301',
                'title': 'Python Data Analysis & Visualization',
                'description': 'Analyze real datasets using Pandas, NumPy, and Matplotlib.',
                'duration': '12 hours',
                'venue': 'Lab 105, Science Building',
                'scheduled_date': today + timedelta(days=20),
                'registration_open': True,
            },
            {
                'workshop_code': 'PY401',
                'title': 'Python Automation & Scripting Bootcamp',
                'description': 'Automate repetitive tasks, web scraping, and report generation with Python.',
                'duration': '2 days',
                'venue': 'Online',
                'scheduled_date': today + timedelta(days=25),
                'registration_open': True,
            },
            {
                'workshop_code': 'WEB101',
                'title': 'Modern HTML5 & CSS3 Responsive Design',
                'description': 'Master Flexbox, CSS Grid, and accessible web layouts.',
                'duration': '3 weeks',
                'venue': 'Online',
                'scheduled_date': today + timedelta(days=12),
                'registration_open': True,
            },
            {
                'workshop_code': 'DB102',
                'title': 'SQL & Relational Database Design',
                'description': 'Understand normalization, indexing, joins, and query optimization in SQLite and PostgreSQL.',
                'duration': '10 hours',
                'venue': 'Room 204, Tech Campus',
                'scheduled_date': today + timedelta(days=18),
                'registration_open': True,
            },
            {
                'workshop_code': 'SEC101',
                'title': 'Web Application Security Essentials',
                'description': 'Protect web apps against CSRF, XSS, SQL injection, and authentication flaws.',
                'duration': '8 hours',
                'venue': 'Auditorium B',
                'scheduled_date': today + timedelta(days=5),
                'registration_open': False,
            },
        ]

        created_workshops = {}
        for item in workshops_data:
            ws, _ = Workshop.objects.update_or_create(
                workshop_code=item['workshop_code'],
                defaults=item
            )
            created_workshops[item['workshop_code']] = ws

        registrations_data = [
            {
                'registration_id': 'REG-1111AAAA',
                'full_name': 'Nadia Rahman',
                'email': 'nadia.rahman@example.com',
                'phone': '+880 1711-111111',
                'workshop': created_workshops['PY101'],
                'message': 'Excited to start learning Python!',
                'status': Registration.STATUS_PENDING,
            },
            {
                'registration_id': 'REG-2222BBBB',
                'full_name': 'Tanvir Ahmed',
                'email': 'tanvir.ahmed@example.com',
                'phone': '+880 1811-222222',
                'workshop': created_workshops['PY201'],
                'message': 'Looking forward to building Django projects.',
                'status': Registration.STATUS_CONFIRMED,
            },
            {
                'registration_id': 'REG-3333CCCC',
                'full_name': 'Farhana Karim',
                'email': 'farhana.karim@example.com',
                'phone': '+880 1911-333333',
                'workshop': created_workshops['SEC101'],
                'message': 'Registered before seats filled up.',
                'status': Registration.STATUS_CANCELLED,
            },
        ]

        for reg in registrations_data:
            Registration.objects.update_or_create(
                registration_id=reg['registration_id'],
                defaults=reg
            )

        self.stdout.write(self.style.SUCCESS(
            'Seeded 7 workshops (4 Python, 1 closed) and 3 registrations (Pending, Confirmed, Cancelled).'
        ))
