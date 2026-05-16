from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Property, Booking, Review

admin.site.register(User, UserAdmin)
admin.site.register(Property)
admin.site.register(Booking)
admin.site.register(Review)
