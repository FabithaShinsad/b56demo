from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as _
from decimal import Decimal

# 1. Custom User Model
class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        TECHNICIAN = "TECHNICIAN", "Technician"
        CLIENT = "CLIENT", "Client"

    user_type = models.CharField(
        max_length=20, 
        choices=Role.choices, 
        default=Role.CLIENT
    )
    phone_number = models.CharField(max_length=15, blank=True)

# 2. Category Model
class Category(models.Model):
    name = models.CharField(max_length=100)  # e.g., Electrical, Plumbing
    description = models.TextField(blank=True)
    icon = models.ImageField(upload_to='category_icons/', blank=True)

    def __str__(self):
        return self.name

# 3. Technician Profile
class TechnicianProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='tech_profile')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    bio = models.TextField(blank=True)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    is_verified = models.BooleanField(default=False)  # For Admin control
    profile_pic = models.ImageField(upload_to='pro_pic/',blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.category}"

# 4. Client Profile
class ClientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='client_profile')
    address = models.TextField()
    city = models.CharField(max_length=100)

# 5. Availability Model
class Availability(models.Model):
    technician = models.ForeignKey(TechnicianProfile, on_delete=models.CASCADE, related_name='availability')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_booked = models.BooleanField(default=False)

# 6. Booking Model
class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending Approval"
        CONFIRMED = "CONFIRMED", "Confirmed"
        WORK_DONE = "WORK_DONE", "Work Completed"
        PAID = "PAID", "Paid"
        CANCELLED = "CANCELLED", "Cancelled"

    client = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'user_type': User.Role.CLIENT})
    technician = models.ForeignKey(TechnicianProfile, on_delete=models.CASCADE)
    scheduled_at = models.DateTimeField()
    working_time = models.IntegerField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

# 7. Payment & Commission Model
class Transaction(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    commission_rate = models.DecimalField(max_digits=5, decimal_places=2, default=10.00) # e.g., 10%
    admin_earnings = models.DecimalField(max_digits=10, decimal_places=2)
    technician_earnings = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Calculate commission logic before saving
        self.admin_earnings = (self.amount_paid * self.commission_rate) / 100
        self.technician_earnings = self.amount_paid - self.admin_earnings
        super().save(*args, **kwargs)

# 8. Review Model
class Review(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])
    comment = models.TextField(blank=True)
class Order(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    
