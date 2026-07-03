from decimal import Decimal

from accounts.models import User
from django.core.validators import MinValueValidator
from django.db import models

from products.models import Product , TimeStampedModel , ActiveModel


class Cart(TimeStampedModel):

    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name="cart")

    def __str__(self):
        return f"Cart of {self.user.email}"
    

    @property
    def sub_total(self):
        items = self._prefetched_objects_cache.get("items",self.items.select_related("product"))
        return sum( (item.product.price * item.quantity for item in items) , Decimal("0.00"))
    
    @property
    def delivery(self):
        if self.sub_total < Decimal("100.00"):
            return Decimal("5.00")
        return Decimal("0.00")
    
    @property
    def total(self):
        total = self.sub_total + self.delivery
        return total

    @property
    def items_count(self):
        items = self._prefetched_objects_cache.get(
            "items",
            self.items.all()
        )

        return sum(item.quantity for item in items)
    
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Cart"
        verbose_name_plural = "Carts"
        db_table = "carts"


class CartItem(models.Model):

    cart = models.ForeignKey(Cart,on_delete=models.CASCADE,related_name="items")
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name="cart_items")
    quantity = models.PositiveIntegerField(default=1,validators=[MinValueValidator(1)])

    class Meta:
        ordering = ["id"]
        verbose_name = "Cart item"
        verbose_name_plural = "Cart items"
        db_table = "cart_items"

        constraints = [
            models.UniqueConstraint(
                fields=["cart", "product"],
                name="unique_product_per_cart",
            )
        ]

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    @property
    def subtotal(self):
        return self.product.price * self.quantity