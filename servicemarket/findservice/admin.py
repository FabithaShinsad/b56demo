from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(User)
admin.site.register(Category)
admin.site.register(TechnicianProfile)
admin.site.register(ClientProfile)
admin.site.register(Availability)
admin.site.register(Booking)
admin.site.register(Transaction)
admin.site.register(Review)
