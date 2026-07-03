from django.contrib import admin

from .models import (
    Category,
    Brand,
    Product,
    ProductPicture,
    ProductFeature,
    ProductDescription,
    Wishlist
)


# ===========================
# Common Actions
# ===========================

@admin.action(description="Mark selected items as active")
def make_active(modeladmin, request, queryset):
    queryset.update(is_active=True)


@admin.action(description="Mark selected items as inactive")
def make_inactive(modeladmin, request, queryset):
    queryset.update(is_active=False)


@admin.action(description="Mark selected products as featured")
def make_featured(modeladmin, request, queryset):
    queryset.update(is_featured=True)


@admin.action(description="Remove featured status")
def remove_featured(modeladmin, request, queryset):
    queryset.update(is_featured=False)


@admin.action(description="Publish selected products")
def publish_products(modeladmin, request, queryset):
    queryset.update(is_published=True)


@admin.action(description="Unpublish selected products")
def unpublish_products(modeladmin, request, queryset):
    queryset.update(is_published=False)


# ===========================
# Product Inlines
# ===========================

class ProductPictureInline(admin.TabularInline):
    model = ProductPicture
    extra = 0
    fields = (
        "image",
        "sort_order",
        "is_active",
    )
    ordering = ("sort_order",)


class ProductFeatureInline(admin.TabularInline):
    model = ProductFeature
    extra = 0
    fields = (
        "title",
        "value",
        "sort_order",
        "is_active",
    )
    ordering = ("sort_order",)


class ProductDescriptionInline(admin.TabularInline):
    model = ProductDescription
    extra = 0
    fields = (
        "content",
        "sort_order",
        "is_active",
    )
    ordering = ("sort_order",)


# ===========================
# Category Admin
# ===========================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "slug",
        "id",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "name",
        "slug",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = ("id",)

    actions = [
        make_active,
        make_inactive,
    ]

    fieldsets = (
        (
            None,
            {
                "fields": (
                    "name",
                    "slug",
                    "icon",
                    "is_active",
                )
            },
        ),
        (
            "Timestamps",
            {
                "classes": ("collapse",),
                "fields": (
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )


# ===========================
# Brand Admin
# ===========================

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "slug",
        "id",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "name",
        "slug",
    )

    filter_horizontal = (
        "categories",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = ("id",)

    actions = [
        make_active,
        make_inactive,
    ]

    fieldsets = (
        (
            None,
            {
                "fields": (
                    "name",
                    "slug",
                    "logo",
                    "categories",
                    "is_active",
                )
            },
        ),
        (
            "Timestamps",
            {
                "classes": ("collapse",),
                "fields": (
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )


# ===========================
# Product Admin
# ===========================

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    inlines = [
        ProductPictureInline,
        ProductFeatureInline,
        ProductDescriptionInline,
    ]

    list_display = (
        "name",
        "sku",
        "id",
        "category",
        "brand",
        "price",
        "stock",
        "discount",
        "is_published",
        "is_featured",
        "is_active",
        "created_at",
    )

    list_filter = (
        "category",
        "brand",
        "is_active",
        "is_published",
        "is_featured",
        "created_at",
    )

    search_fields = (
        "name",
        "sku",
        "slug",
        "featured_description",
    )

    autocomplete_fields = (
        "category",
        "brand",
    )

    readonly_fields = (
        "views_count",
        "published_at",
        "created_at",
        "updated_at",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    ordering = ("-created_at",)

    actions = [
        make_active,
        make_inactive,
        make_featured,
        remove_featured,
        publish_products,
        unpublish_products,
    ]

    fieldsets = (
        (
            "Basic Information",
            {
                "fields": (
                    "name",
                    "slug",
                    "sku",
                    "category",
                    "brand",
                )
            },
        ),
        (
            "Media",
            {
                "fields": (
                    "featured_image",
                )
            },
        ),
        (
            "Pricing",
            {
                "fields": (
                    "price",
                    "old_price",
                )
            },
        ),
        (
            "Inventory",
            {
                "fields": (
                    "stock",
                )
            },
        ),
        (
            "Description",
            {
                "fields": (
                    "featured_description",
                )
            },
        ),
        (
            "Status",
            {
                "fields": (
                    "is_active",
                    "is_published",
                    "is_featured",
                    "published_at",
                )
            },
        ),
        (
            "Statistics",
            {
                "classes": ("collapse",),
                "fields": (
                    "views_count",
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )

    def get_queryset(self, request):
        return (
            super()
            .get_queryset(request)
            .select_related(
                "category",
                "brand",
            )
            .prefetch_related(
                "descriptions",
                "pictures",
                "features"
            )
        )
    
@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    # Columns to display in the admin list view
    list_display = ('id', 'user', 'get_user_email', 'product', 'created_at')
    
    # Adds a sidebar filter on the right side
    list_filter = ('created_at', 'user', 'product')
    
    # Adds a search bar at the top (searches user email, username, and product name)
    search_fields = ('user__username', 'user__email', 'product__name')
    
    # Makes the creation timestamp read-only
    readonly_fields = ('created_at',)

    # Custom method to pull the user's email into the list display column
    @admin.display(ordering='user__email', description='User Email')
    def get_user_email(self, obj):
        return obj.user.email