"""
Management command to seed the database with test data.
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from faker import Faker

User = get_user_model()
fake = Faker()


class Command(BaseCommand):
    """Seed database with test users."""
    
    help = 'Seed database with test data'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--users',
            type=int,
            default=10,
            help='Number of users to create'
        )
    
    def handle(self, *args, **options):
        num_users = options['users']
        
        self.stdout.write(f'Creating {num_users} test users...')
        
        roles = [User.USER, User.STAFF, User.ADMIN]
        created_count = 0
        
        for i in range(num_users):
            email = fake.email()
            username = fake.user_name()
            
            # Skip if user exists
            if User.objects.filter(email=email).exists():
                continue
            
            user = User.objects.create_user(
                email=email,
                username=username,
                password='password123',
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                phone=fake.phone_number()[:17],
                role=fake.random_element(roles),
                is_verified=fake.boolean(chance_of_getting_true=80)
            )
            created_count += 1
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} test users')
        )
