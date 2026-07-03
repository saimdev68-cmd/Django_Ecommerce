from products.models import Category , Brand , Wishlist
from carts.models import CartItem
from products.services.cache_service import get_category_data , get_brand_data

def all(request):
    if request.user.is_authenticated:
        wishlist_product_ids = Wishlist.objects.filter(user=request.user).values_list("product_id",flat=True)
        cart = request.user.cart
        count_cart_items = CartItem.objects.filter(cart=cart).count()
        count_wishlist_items = len(list(wishlist_product_ids))
    else:
        wishlist_product_ids = []
        count_wishlist_items = 0
        count_cart_items = 0
    return {
        "categories":get_category_data(),
        "brands":get_brand_data(),
        "wishlist_product_ids":wishlist_product_ids,
        "count_wishlist_items":count_wishlist_items,
        "count_cart_items":count_cart_items
    }