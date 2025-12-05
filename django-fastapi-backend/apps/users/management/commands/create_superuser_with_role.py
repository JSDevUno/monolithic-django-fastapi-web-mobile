"""
Management command to create a superuser with role assignment.
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    """Create a superuser with role assignment."""
    
    help = 'Create a superuser with SUPER_ADMIN role'
    
    def add_arguments(self, parser):
        parser.add_argument('--email', type=str, help='User email address')
        parser.add_argument('--username', type=str, help='Username')
        parser.add_argument('--password', type=str, help='Password')
        parser.add_argument('--noinput', action='store_true', help='No input mode')
    
    def handle(self, *args, **options):
        if options['noinput']:
            email = options.get('email')
            username = options.get('username')
            password = options.get('password')
            
            if not all([email, username, password]):
                self.stdout.write(
                    self.style.ERROR('Email, username, and password required in noinput mode')
                )
                return
        else:
            email = input('Email: ')
            username = input('Username: ')
            password = input('Password: ')
        
        if User.objects.filter(email=email).exists():
            self.stdout.write(self.style.ERROR(f'User with email {email} already exists'))
            return
        
        user = User.objects.create_superuser(
            email=email,
            username=username,
            password=password
        )
        
        self.stdout.write(
            self.style.SUCCESS(f'Superuser {email} created with SUPER_ADMIN role')
        )
