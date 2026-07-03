from .models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from carts.models import Cart

@receiver(post_save,sender=User)
def create_user_cart(instance,created,**kwargs):
    if created:
        return Cart.objects.get_or_create(user=instance)