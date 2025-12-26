import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Job_Portal_Config.settings')
django.setup()

from core_app.models import CustomUser

try:
    if not CustomUser.objects.filter(username='testadmin').exists():
        CustomUser.objects.create_superuser('testadmin', 'testadmin@example.com', 'password123')
        print("Superuser 'testadmin' created successfully.")
    else:
        print("Superuser 'testadmin' already exists.")
except Exception as e:
    print(f"Error creating superuser: {e}")
