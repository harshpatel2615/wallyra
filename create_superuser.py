import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'harshclicks.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

if User.objects.filter(username='admin').exists():
    print('Superuser already exists')
else:
    User.objects.create_superuser('admin', 'admin@wallyra.com', 'admin123')
    print('Superuser created successfully')
    print('Username: admin')
    print('Email: admin@wallyra.com')
    print('Password: admin123')
