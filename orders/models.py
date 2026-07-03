from decimal import Decimal
from uuid import uuid4
from django.db.models import Q
from accounts.models import User
from django.db import models
from django.utils import timezone

from products.models import Product , TimeStampedModel
from django.core.validators import MinValueValidator

class OrderStatus(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        PROCESSING = "processing", "Processing"
        SHIPPED = "shipped", "Shipped"
        DELIVERED = "delivered", "Delivered"
        CANCELLED = "cancelled", "Cancelled"
        REFUNDED = "refunded", "Refunded"

class PaymentStatus(models.TextChoices):
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        FAILED = "failed", "Failed"
        REFUNDED = "refunded", "Refunded"

class Order(TimeStampedModel):

    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)

    order_number = models.CharField(max_length=30,unique=True,editable=False)

    status = models.CharField(max_length=20,choices=OrderStatus.choices,default=OrderStatus.PENDING)
    payment_status = models.CharField(max_length=20,choices=PaymentStatus.choices,default=PaymentStatus.PENDING)

    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=50)

    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=50)
    country = models.CharField(max_length=100)

    subtotal = models.DecimalField(max_digits=12,decimal_places=2,default=Decimal("0.00"),validators=[MinValueValidator(Decimal("0.00"))])
    shipping_cost = models.DecimalField(max_digits=12,decimal_places=2,default=Decimal("0.00"),validators=[MinValueValidator(Decimal("0.00"))])
    total = models.DecimalField(max_digits=12,decimal_places=2,default=Decimal("0.00"),validators=[MinValueValidator(Decimal("0.00"))])

    stripe_session_id = models.CharField(null=True,blank=True,max_length=255)

    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Order"
        verbose_name_plural = "Orders"
        db_table = "orders"
        indexes = [
            models.Index(fields=["status"]),
            models.Index(fields=["payment_status"]),
            models.Index(fields=["created_at"]),
        ]
        constraints = [
            models.CheckConstraint(
                condition=Q(subtotal__gte=0),
                name="subtotal_positive",
            ),
            models.CheckConstraint(
                condition=Q(shipping_cost__gte=0),
                name="shipping_cost_positive",
            ),
            models.CheckConstraint(
                condition=Q(total__gte=0),
                name="order_total_positive",
            )
        ]

    def __str__(self):
        return self.order_number

    def save(self, *args, **kwargs):
        if not self.order_number:
            date_part = timezone.now().strftime("%Y%m%d")
            unique_part = str(uuid4()).split("-")[0].upper()
            self.order_number = f"ORD-{date_part}-{unique_part}"
        super().save(*args, **kwargs)

class OrderItem(models.Model):

    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name="items")
    product = models.ForeignKey(Product,on_delete=models.SET_NULL,related_name="order_items",null=True,blank=True)

    product_name = models.CharField(max_length=255)
    product_sku = models.CharField(max_length=255)

    quantity = models.PositiveIntegerField(default=1)

    product_price = models.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(Decimal("0.00"))])
    subtotal = models.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(Decimal("0.00"))])

    class Meta:
        ordering = ["id"]
        verbose_name = "Order Item"
        verbose_name_plural = "Order Items"
        db_table = "order_items"
        constraints = [
            models.CheckConstraint(
                condition=Q(product_price__gte=0),
                name="orderitem_price_positive",
            ),
            models.CheckConstraint(
                condition=Q(subtotal__gte=0),
                name="sub_total_positive",
            ),
            models.CheckConstraint(
                condition=Q(quantity__gte=1),
                name="orderitem_quantity_positive",
            )
        ]

    def __str__(self):
        return f"{self.product_name} x {self.quantity}"