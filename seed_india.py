import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "marketplace.settings")
django.setup()

from core.models import User, Property

user = User.objects.get(username="admin")
if not Property.objects.filter(country="INDIA").exists():
    Property.objects.create(
        owner=user, title="Luxury Flat in Mumbai", description="Sea-facing 4BHK apartment in South Mumbai.", price=150000000, location="Mumbai", property_type="APARTMENT", country="INDIA"
    )
    Property.objects.create(
        owner=user, title="Commercial Hub in Delhi", description="Spacious office space with excellent metro connectivity.", price=80000000, location="Connaught Place, Delhi", property_type="OFFICE", country="INDIA"
    )
    print("Dummy Indian properties created!")
else:
    print("Indian properties already exist.")
