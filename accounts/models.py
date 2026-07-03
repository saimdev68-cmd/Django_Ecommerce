from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import UserManager

# Create your models here.

class User(AbstractUser):

    username = None
    first_name = None
    last_name = None

    email = models.EmailField(unique=True , verbose_name="Email Address")
    full_name = models.CharField(max_length=255,blank=True)
    profile_image = models.ImageField(upload_to="profile/",default="default.png")

    pending_email = models.EmailField(null=True,blank=True)

    otp = models.CharField(max_length=255,null=True,blank=True)
    otp_created_at = models.DateTimeField(null=True,blank=True)
    otp_attempt = models.PositiveIntegerField(default=0)
    otp_block_time = models.DateTimeField(null=True,blank=True)

    is_verified = models.BooleanField(default=False)

    date_joined = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    REQUIRED_FIELDS = []
    USERNAME_FIELD = "email"

    objects = UserManager()

    def __str__(self):
        return self.email
    