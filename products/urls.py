from django.urls import path
from . import views

urlpatterns = [
    path("",views.HomeView.as_view(),name="home"),
    path("category/",views.CategoryListView.as_view(),name="category_list"),
    path("featured/",views.FeaturedProductListView.as_view(),name="featured_products"),
    path("products/<slug:slug>/",views.ProductDetailView.as_view(),name="product_detail"),
    path("category/<slug:category_slug>/",views.CategoryProductListView.as_view(),name="category-products"),
    path("brand/<slug:brand_slug>/",views.BrandProductListView.as_view(),name="brand-products"),
    path("search",views.SearchView.as_view(),name="search"),
    path("best-seller/",views.BestSellerListView.as_view(),name="best-seller"),
    path("new-arrival/",views.NewArrivalListView.as_view(),name="new-arrival"),
    path('brand/',views.BrandListView.as_view(),name="brand-list"),
    path("deals/",views.DealListView.as_view(),name="deals"),
    path("add-to-wishlist/<slug:slug>/",views.AddToWishlist.as_view(),name="add-to-wishlist"),
    path("remove-from-wishlist/<slug:slug>/",views.RemoveFromWishlist.as_view(),name="remove-from-wishlist"),
    path("wishlist/",views.WishlistView.as_view(),name="wishlist")
]