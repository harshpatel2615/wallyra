import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'harshclicks.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Delete existing admin user if exists
if User.objects.filter(username='admin').exists():
    User.objects.filter(username='admin').delete()
    print('Old superuser deleted')

# Create new superuser
User.objects.create_superuser('admin', 'admin@wallyra.com', 'admin123')
print('New superuser created successfully')
print('Username: admin')
print('Email: admin@wallyra.com')
print('Password: admin123')
