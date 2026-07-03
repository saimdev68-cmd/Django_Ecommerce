from django.core.cache import cache
from products.models import Product , Category , Brand
from core.cache_keys import HOME_CACHE_KEY , CATEGORY_CACHE_KEY , BRAND_CACHE_KEY

CACHE_TIMEOUT = 600

def get_home_data():
    data = cache.get(HOME_CACHE_KEY)
    if not data:
        qs = Product.objects.select_related("brand").public()
        data = {
            "featured_products": list(qs.featured()[:8]),
            "best_sellers": list(qs[:4]),
            "new_arrivals": list(qs.order_by("-published_at")[:4]),
        }
        cache.set(HOME_CACHE_KEY, data, CACHE_TIMEOUT)
    return data

def get_category_data():
    data = cache.get(CATEGORY_CACHE_KEY)
    if not data:
        qs = Category.objects.active()
        data = qs
        cache.set(CATEGORY_CACHE_KEY,data,CACHE_TIMEOUT)
    return data

def get_brand_data():
    data = cache.get(BRAND_CACHE_KEY)
    if not data:
        qs = Brand.objects.active()
        data = qs
        cache.set(BRAND_CACHE_KEY,data,CACHE_TIMEOUT)
    return data