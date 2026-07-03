from django.urls import path

from . import views

urlpatterns = [
   
   path("",views.CartView.as_view(),name="cart"),
   path("add_to_cart/<int:pk>/",views.AddToCartView.as_view(),name="add_to_cart"),
   path("remove_from_cart/<int:pk>/",views.RemoveFromCartView.as_view(),name="remove_from_cart"),
   path("increase_quantity/<int:pk>/",views.IncreaseQuantityView.as_view(),name="increase_quantity"),
   path("decrease_quantity/<int:pk>/",views.DecreaseQuantityView.as_view(),name="decrease_quantity"),
   path("update/<int:pk>/",views.UpdateQuantityView.as_view(),name="update_quantity"),
]