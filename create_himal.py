import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "marketplace.settings")
django.setup()

from core.models import User

username = "himalkhadka"
password = "Password123!"

if not User.objects.filter(username=username).exists():
    user = User.objects.create_superuser(username, f"{username}@example.com", password)
    user.first_name = "Himal"
    user.last_name = "Khadka"
    user.role = "ADMIN"
    user.save()
    print(f"Created user: {username}")
else:
    user = User.objects.get(username=username)
    user.set_password(password)
    user.first_name = "Himal"
    user.last_name = "Khadka"
    user.is_superuser = True
    user.is_staff = True
    user.role = "ADMIN"
    user.save()
    print(f"Updated user: {username}")
