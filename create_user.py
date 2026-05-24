import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "marketplace.settings")
django.setup()

from core.models import User

username = "reetishshrestha"
password = "Password123!"
email = "reetish@example.com"

if not User.objects.filter(username=username).exists():
    user = User.objects.create_superuser(username, email, password)
    user.first_name = "Reetish"
    user.last_name = "Shrestha"
    user.role = "ADMIN"
    user.save()
    print(f"Created user: {username}")
else:
    user = User.objects.get(username=username)
    user.set_password(password)
    user.first_name = "Reetish"
    user.last_name = "Shrestha"
    user.is_superuser = True
    user.is_staff = True
    user.role = "ADMIN"
    user.save()
    print(f"Updated user: {username}")
