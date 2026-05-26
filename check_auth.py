import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "marketplace.settings")
django.setup()

from django.contrib.auth import authenticate
from core.models import User

username = "reetishshrestha"
password = "Password123!"

user = authenticate(username=username, password=password)
if user is not None:
    print("Authentication successful!")
else:
    print("Authentication failed.")
    
    # Try resetting it again
    try:
        u = User.objects.get(username=username)
        u.set_password(password)
        u.save()
        print("Password reset again. Please try again.")
    except User.DoesNotExist:
        print("User does not exist in DB!")
