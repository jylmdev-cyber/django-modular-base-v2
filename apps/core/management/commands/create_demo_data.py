from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
import random

class Command(BaseCommand):
    help = 'Creates demo users for testing purposes'

    def add_arguments(self, parser):
        parser.add_argument(
            '--count',
            type=int,
            default=20,
            help='Number of demo users to create (default: 20)'
        )
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing demo users before creating new ones'
        )

    def handle(self, *args, **options):
        count = options['count']
        clear = options['clear']

        # Clear existing demo users if requested
        if clear:
            demo_users = User.objects.filter(username__startswith='demo_')
            deleted_count = demo_users.count()
            demo_users.delete()
            self.stdout.write(
                self.style.SUCCESS(f'Deleted {deleted_count} existing demo users')
            )

        # Sample data for realistic users
        first_names = [
            'John', 'Jane', 'Michael', 'Emily', 'David', 'Sarah', 'Robert', 'Lisa',
            'James', 'Mary', 'William', 'Patricia', 'Richard', 'Jennifer', 'Thomas',
            'Elizabeth', 'Charles', 'Linda', 'Daniel', 'Barbara', 'Matthew', 'Susan',
            'Anthony', 'Jessica', 'Mark', 'Karen', 'Donald', 'Nancy', 'Steven', 'Betty'
        ]
        
        last_names = [
            'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller',
            'Davis', 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez',
            'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin',
            'Lee', 'Thompson', 'White', 'Harris', 'Clark', 'Lewis', 'Robinson', 'Walker'
        ]

        companies = [
            'TechCorp', 'DataSystems', 'CloudWorks', 'InnovateLabs', 'DigitalHub',
            'SmartSolutions', 'FutureTech', 'WebMasters', 'CodeFactory', 'DevStudio'
        ]

        created_count = 0
        now = timezone.now()

        self.stdout.write(f'Creating {count} demo users...')

        for i in range(count):
            # Random name generation
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            username = f'demo_{first_name.lower()}_{last_name.lower()}_{i+1}'
            email = f'{first_name.lower()}.{last_name.lower()}{i+1}@{random.choice(companies).lower()}.com'

            # Random registration date (within last 180 days)
            days_ago = random.randint(0, 180)
            date_joined = now - timedelta(days=days_ago)

            # Random status
            is_active = random.choice([True, True, True, False])  # 75% active
            is_staff = random.choice([True, False, False, False])  # 25% staff

            try:
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password='demo123',
                    first_name=first_name,
                    last_name=last_name,
                    is_active=is_active,
                    is_staff=is_staff,
                )
                
                # Set custom date_joined
                user.date_joined = date_joined
                user.save()

                # Create profile with additional data
                if hasattr(user, 'profile'):
                    user.profile.phone = f'+1-{random.randint(200,999)}-{random.randint(100,999)}-{random.randint(1000,9999)}'
                    user.profile.address = f'{random.randint(100,9999)} {random.choice(last_names)} St, City, State {random.randint(10000,99999)}'
                    user.profile.bio = f'Demo user for {random.choice(companies)}. Joined {days_ago} days ago.'
                    user.profile.save()

                created_count += 1
                
                if (i + 1) % 5 == 0:
                    self.stdout.write('.', ending='')

            except Exception as e:
                self.stdout.write(
                    self.style.WARNING(f'\nFailed to create user {username}: {str(e)}')
                )

        self.stdout.write('')
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} demo users!')
        )
        self.stdout.write(
            self.style.SUCCESS('All demo users have password: demo123')
        )
