import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "marketplace.settings")
django.setup()

from core.models import User

password = "Password123!"

# 1. Reetish Shrestha -> ADMIN
user_reetish, _ = User.objects.get_or_create(username="reetishshrestha")
user_reetish.set_password(password)
user_reetish.first_name = "Reetish"
user_reetish.last_name = "Shrestha"
user_reetish.role = "ADMIN"
user_reetish.is_superuser = True
user_reetish.is_staff = True
user_reetish.save()
print("Updated Reetish Shrestha (ADMIN)")

# 2. Himal Khadka -> SELLER
user_himal, _ = User.objects.get_or_create(username="himalkhadka")
user_himal.set_password(password)
user_himal.first_name = "Himal"
user_himal.last_name = "Khadka"
user_himal.role = "SELLER"
user_himal.is_superuser = False
user_himal.is_staff = False
user_himal.save()
print("Updated Himal Khadka (SELLER)")

# 3. Soloman Magar -> BUYER
user_soloman, _ = User.objects.get_or_create(username="solomanmagar")
user_soloman.set_password(password)
user_soloman.first_name = "Soloman"
user_soloman.last_name = "Magar"
user_soloman.role = "BUYER"
user_soloman.is_superuser = False
user_soloman.is_staff = False
user_soloman.save()
print("Updated Soloman Magar (BUYER)")
