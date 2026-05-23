import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "marketplace.settings")
django.setup()

from core.models import User, Property

if not User.objects.filter(username="admin").exists():
    user = User.objects.create_superuser("admin", "admin@example.com", "admin")
    
    # Add dummy properties
    Property.objects.create(
        owner=user, title="Luxury Villa in Baneshwor", description="Beautiful 5 bedroom villa with a swimming pool and excellent modern design.", price=50000000, location="Baneshwor, Kathmandu", property_type="HOUSE"
    )
    Property.objects.create(
        owner=user, title="Modern Apartment in Patan", description="Spacious 3BHK apartment overlooking the city. Fully furnished.", price=25000000, location="Patan, Lalitpur", property_type="APARTMENT"
    )
    Property.objects.create(
        owner=user, title="Prime Land in Bhaktapur", description="4 Aana land suitable for building a house or a commercial shop.", price=15000000, location="Bhaktapur", property_type="LAND"
    )
    Property.objects.create(
        owner=user, title="Commercial Office Space", description="Fully air-conditioned office space in the heart of the business district.", price=12000000, location="Thamel, Kathmandu", property_type="OFFICE"
    )
    print("Superuser and dummy properties created successfully!")
else:
    print("Data already exists.")
