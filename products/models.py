from django.db import models , transaction , IntegrityError
from django.utils import timezone
from django.db.models import Q, F
from django.utils.text import slugify
from django.core.validators import MinValueValidator

from .uploads import product_upload_path
from .querysets import ActiveQuerySet, ProductQuerySet

from django.contrib.auth import get_user_model

User = get_user_model()

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class ActiveModel(models.Model):
    is_active = models.BooleanField(default=True)
    objects = ActiveQuerySet.as_manager()

    class Meta:
        abstract = True

class SlugModel(models.Model):
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    class Meta:
        abstract = True

    @property
    def slug_source(self):
        raise NotImplementedError

    def generate_slug(self, value):
        base_slug = slugify(value)
        slug = base_slug
        model = self.__class__
        counter = 1
        while model.objects.filter(slug=slug).exclude(pk=self.pk).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1
        return slug
    
    def save(self, *args, **kwargs):
        if self.pk or self.slug:
            return super().save(*args, **kwargs)
        
        for i in range(10):
            self.slug = self.generate_slug(self.slug_source)
            try:
                with transaction.atomic():
                    return super().save(*args, **kwargs)
            except IntegrityError:
                self.slug = ""
        raise IntegrityError(
            "Unable to generate unique slug"
        )

    
class SortOrderingModel(models.Model):
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        abstract = True

class Category(SlugModel,TimeStampedModel, ActiveModel):
    name = models.CharField(max_length=255, unique=True)
    icon = models.ImageField(upload_to="category/",null=True,blank=True)

    @property
    def slug_source(self):
        return self.name

    class Meta:
        ordering = ["id"]
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        db_table = "categories"

    def __str__(self):
        return self.name


class Brand(SlugModel,TimeStampedModel, ActiveModel):
    categories = models.ManyToManyField(Category, blank=True, related_name="brands")
    name = models.CharField(max_length=255, unique=True)
    logo = models.ImageField(upload_to="brands/",null=True,blank=True)

    @property
    def slug_source(self):
        return self.name

    class Meta:
        ordering = ["id"]
        verbose_name = "Brand"
        verbose_name_plural = "Brands"
        db_table = "brands"

    def __str__(self):
        return self.name


class Product(SlugModel,TimeStampedModel, ActiveModel):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, related_name="products", blank=True, null=True)

    name = models.CharField(max_length=255)
    sku = models.CharField(max_length=100, unique=True)

    featured_image = models.ImageField(upload_to=product_upload_path,null=True,blank=True)

    featured_description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    old_price = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True, validators=[MinValueValidator(0)])

    stock = models.PositiveIntegerField(default=0)
    views_count = models.PositiveIntegerField(default=0)

    is_published = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    
    published_at = models.DateTimeField(null=True, blank=True)

    objects = ProductQuerySet.as_manager()

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Product"
        verbose_name_plural = "Products"
        db_table = "products"
        constraints = [
            models.CheckConstraint(condition=Q(price__gte=0), name="product_price_positive"),
            models.CheckConstraint(condition=Q(old_price__gte=0) | Q(old_price__isnull=True), name="product_old_price_positive"),
            models.CheckConstraint(condition=Q(old_price__gte=F("price")) | Q(old_price__isnull=True), name="product_old_price_greater"),
        ]
        indexes = [
            models.Index(fields=["is_active","is_published"]),
            models.Index(fields=["is_active","is_featured","is_published"]),
            models.Index(fields=["is_active","created_at"]),
            models.Index(fields=["is_active","published_at"]),
            models.Index(fields=["category","is_active","is_published"]),
            models.Index(fields=["brand","is_active","is_published"]),
        ]

    @property
    def slug_source(self):
        return self.name
    
    @property
    def discount(self):
        if self.old_price and self.old_price > 0:
            discount_percentage = ((self.old_price - self.price) / self.old_price) * 100
            return round(discount_percentage)
        return 0
        
    def save(self, *args, **kwargs):
        if self.is_published and not self.published_at:
            self.published_at = timezone.now()
        elif not self.is_published:
            self.published_at = None
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ProductDescription(TimeStampedModel, ActiveModel,SortOrderingModel):

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="descriptions")
    content = models.TextField()

    def __str__(self):
        return f"Specs for {self.product.name}"
    
    class Meta:
        ordering = ["sort_order"]
        verbose_name = "Product Description"
        verbose_name_plural = "Product Descriptions"
        db_table = "product_descriptions"
    
    
class ProductPicture(TimeStampedModel, ActiveModel,SortOrderingModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="pictures")
    image = models.ImageField(upload_to=product_upload_path)

    class Meta:
        ordering = ["sort_order"]
        verbose_name = "Product Picture"
        verbose_name_plural = "Product Pictures"
        db_table = "product_pictures"

    def __str__(self):
        return f"Image of {self.product.name}"
        
class ProductFeature(TimeStampedModel, ActiveModel,SortOrderingModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="features")
    title = models.CharField(max_length=255)
    value = models.TextField()

    def __str__(self):
        return f"{self.title} - {self.product.name}"
    
    class Meta:
        ordering = ["sort_order"]
        verbose_name = "Product Feature"
        verbose_name_plural = "Product Features"
        db_table = "product_features"

class Wishlist(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="wishlists")
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name="wishlists")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"wishlist {self.user.email} - {self.product.name}"