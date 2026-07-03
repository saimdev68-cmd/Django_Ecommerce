from django.contrib import messages
from django.shortcuts import redirect , get_object_or_404

from products.models import Product

from .models import Cart, CartItem
from django.views.generic import DetailView , ListView
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Prefetch
from django.http import JsonResponse


class CartView(LoginRequiredMixin,DetailView):

    template_name = "cart.html"
    context_object_name = "cart"

    def get_object(self, queryset = None):
        cart = Cart.objects.prefetch_related(
            Prefetch(
                "items",
                queryset=CartItem.objects.select_related("product")
            )
        ).filter(user=self.request.user).first()
        return cart

class AddToCartView(LoginRequiredMixin,View):
    
    def post(self,request,pk):

        cart , created = Cart.objects.get_or_create(user=self.request.user)
        product = get_object_or_404(Product,pk=pk)
        cart_item , create = CartItem.objects.get_or_create(
            product=product,
            cart=cart,
        )
        if not create:
            cart_item.quantity += 1
            cart_item.save()
            messages.success(request, "Product quantity updated in cart.")
        else:
            messages.success(request, "Product added to cart.")
        
        return redirect ("cart")
    

class RemoveFromCartView(LoginRequiredMixin, View):
    def post(self, request, pk):
        cart_item = get_object_or_404(CartItem,pk=pk,cart__user=request.user)
        cart_item.delete()
        return redirect ("cart")


class IncreaseQuantityView(LoginRequiredMixin, View):
    def post(self, request, pk):
        cart_item = get_object_or_404(CartItem,pk=pk,cart__user=request.user)
        if cart_item.quantity < cart_item.product.stock:
            cart_item.quantity += 1
            cart_item.save()
        return redirect ("cart")


class DecreaseQuantityView(LoginRequiredMixin, View):
    def post(self, request, pk):
        cart_item = get_object_or_404(CartItem,pk=pk,cart__user=request.user)
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
        return redirect ("cart")


class UpdateQuantityView(LoginRequiredMixin, View):
    def post(self,request,pk):
        cart_item = get_object_or_404(CartItem,pk=pk,cart__user=request.user)
        quantity = int(request.POST.get("quantity"))
        if quantity > cart_item.product.stock:
            cart_item.quantity = cart_item.product.stock
            cart_item.save()
        else:
            cart_item.quantity = quantity
            cart_item.save()
        return redirect ("cart")