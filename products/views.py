from .models import Product , Category , Brand , Wishlist
from django.views.generic import ListView , DetailView , TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin 
from django.views import View
from django.shortcuts import get_object_or_404 , redirect
from .services.cache_service import get_home_data

class HomeView(TemplateView):
    template_name = "home.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(get_home_data())
        return context
    
class CategoryListView(TemplateView):
    template_name = "category_list.html"

class FeaturedProductListView(ListView):
    template_name = "product_list.html"
    context_object_name = "products"
    paginate_by = 20

    def get_queryset(self):
        queryset = Product.objects.featured()
        selected_categories = self.request.GET.getlist("category")
        selected_brands = self.request.GET.getlist("brand")
        min = self.request.GET.get("min")
        max = self.request.GET.get("max")
        if selected_categories:
            queryset = queryset.filter(
                category_id__in=selected_categories
            )
        if selected_brands:
            queryset = queryset.filter(
                brand_id__in=selected_brands
            )
        if min:
            queryset = queryset.filter(
                price__gte=min
            )
        if max:
            queryset = queryset.filter(
                price__lte=max
            )
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["selected_categories"] = (self.request.GET.getlist("category"))
        context["selected_brands"] = (self.request.GET.getlist("brand"))
        return context

class BrandListView(TemplateView):

    template_name = "brand_list.html"


class BestSellerListView(ListView):

    template_name = "product_list.html"
    context_object_name = "products"
    paginate_by = 20

    def get_queryset(self):
        return Product.objects.featured()
    
class NewArrivalListView(ListView):

    template_name = "product_list.html"
    context_object_name = "products"
    paginate_by = 20

    def get_queryset(self):
        return Product.objects.featured()
    
class DealListView(ListView):

    template_name = "product_list.html"
    context_object_name = "products"
    paginate_by = 20

    def get_queryset(self):
        return Product.objects.featured()
    
class CategoryProductListView(ListView):

    template_name = "category_product_list.html"
    context_object_name = "products"
    paginate_by = 30

    def get_queryset(self):
        category_slug = self.kwargs.get("category_slug")
        brand_ids = self.request.GET.getlist("brand")
        queryset = Product.objects.filter(category__slug=category_slug)
        if brand_ids:
            queryset = queryset.filter(brand_id__in=brand_ids)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["selected_brands"] = self.request.GET.getlist("brand")
        return context
    
class BrandProductListView(ListView):

    template_name = "brand_product_list.html"
    context_object_name = "products"
    paginate_by = 1

    def get_queryset(self):
        brand_slug = self.kwargs.get("brand_slug")
        queryset = Product.objects.filter(brand__slug=brand_slug)
        return queryset
    
class SearchView(ListView):

    template_name = "product_list.html"
    context_object_name = "products"
    paginate_by = 1

    def get_queryset(self):
        q = self.request.GET.get('q')
        queryset = Product.objects.filter(is_active=True)
        if q:
            queryset = queryset.filter(name__icontains=q)
        return queryset

class ProductDetailView(DetailView):

    template_name = "product_detail.html"
    model = Product
    context_object_name = "product"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        queryset = Product.objects.select_related("brand","category").prefetch_related("pictures","descriptions","features").public()
        return queryset
    
class AddToWishlist(LoginRequiredMixin,View):

    def post(self,request,slug):
        product = get_object_or_404(Product,slug=slug)
        wishlists = Wishlist.objects.filter(user=request.user)
        if wishlists.filter(product=product).exists():
            return redirect ("/")
        else:
            Wishlist.objects.create(
                product=product,
                user=request.user
            )
            return redirect ("/")
        
class RemoveFromWishlist(LoginRequiredMixin,View):

    def post(self,request,slug):
        product = get_object_or_404(Product,slug=slug)
        wishlists = Wishlist.objects.filter(user=request.user)
        if wishlists.filter(product=product).exists():
            wishlist = Wishlist.objects.get(product=product)
            wishlist.delete()
            return redirect ("/")
        else:
            return redirect ("/")
        

class WishlistView(LoginRequiredMixin,ListView):
    template_name = "wishlist.html"
    context_object_name = "wishlists"
    paginate_by = 20

    def get_queryset(self):
        return Wishlist.objects.filter(user=self.request.user)
