from django.views.generic import FormView , TemplateView , ListView , DetailView
from django.urls import reverse_lazy
from django.shortcuts import redirect
from .forms import DeliveryForm
import stripe
from django.conf import settings
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Order , OrderItem , PaymentStatus
from carts.models import Cart , CartItem
from django.db.models import Prefetch

class OrderDeliveryView(FormView):
    template_name = "order_delivery.html"
    form_class = DeliveryForm

    def get_initial(self):
        return self.request.session.get("delivery",{})

    def form_valid(self, form):
        self.request.session["delivery"] = form.cleaned_data
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("order_review")
    
class ReviewView(TemplateView):

    template_name = "order_review.html"

    def dispatch(self,request,*args,**kwargs):
        if not request.session.get("delivery"):
            return redirect("delivery")
        return super().dispatch(request,*args,**kwargs)

    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        context["delivery"] = self.request.session["delivery"]
        context["cart"] = Cart.objects.prefetch_related(
            Prefetch(
                "items",
                queryset=CartItem.objects.select_related("product")
            )
        ).filter(user=self.request.user).first()
        return context

class PaymentView(TemplateView):

    template_name = "order_payment.html"
    

    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        cart = Cart.objects.prefetch_related(
            Prefetch(
                "items",
                queryset=CartItem.objects.select_related("product")
            )
        ).filter(user=self.request.user).first()
        stripe.api_key = settings.STRIPE_SECRET_KEY
        intent = stripe.PaymentIntent.create(amount=int(cart.total* 100),currency="usd",automatic_payment_methods={"enabled": True})
        self.request.session["payment_intent"] = intent.id
        context["client_secret"] = intent.client_secret
        context["stripe_key"] = settings.STRIPE_PUBLIC_KEY
        context["cart"] = cart

        return context 
    
class OrderSuccessView(View):

    def get(self,request,*args,**kwargs):

        delivery = request.session.get("delivery")

        if not delivery:
            return redirect("checkout")

        cart = Cart.objects.prefetch_related(
            Prefetch(
                "items",
                queryset=CartItem.objects.select_related("product")
            )
        ).filter(user=self.request.user).first()

        order = Order.objects.create(
            user= request.user,
            full_name= delivery["full_name"],
            email=    delivery[  "email"],
            phone=    delivery[  "phone"],
            address=    delivery["address"],
            city=    delivery[   "city"],
            state=    delivery[  "state"],
            postal_code=    delivery["postal_code"],
            country=    delivery["country"],
            subtotal=    cart.total,
            total=    cart.total,
            payment_status=PaymentStatus.PAID,)

        for item in (cart.items.all()):
            OrderItem.objects.create(
                order=order,
                product=item.product,
                product_name=item.product.name,
                product_price=item.product.price,
                quantity=item.quantity,
                subtotal=item.product.price * item.quantity,
            )
        cart.items.all().delete()

        request.session.pop("delivery",None)
        request.session.pop("payment_intent",None)

        return redirect("last_order",order_number=order.order_number)
    
class LastOrderView(
    LoginRequiredMixin,
    DetailView
):
    model = Order
    template_name = "last_order.html"
    context_object_name = "order"

    slug_field = "order_number"
    slug_url_kwarg = "order_number"

    def get_queryset(self):
        return Order.objects.filter(
            user=self.request.user
        )

    
    
class OrderDetailView(DetailView):
    model = Order
    template_name = "order_detail.html"
    slug_field = "order_number"

    slug_url_kwarg = "order_number"

    context_object_name = "order"

class OrderListView(
    LoginRequiredMixin,
    ListView
):

    model = Order

    paginate_by = 10

    template_name = (
        "order_list.html"
    )

    context_object_name = (
        "orders"
    )

    def get_queryset(
        self
    ):
        return (
            Order.objects
            .filter(
                user=
                self.request.user
            )
        )
    
class TrackOrderView(TemplateView):
    template_name = "track_order.html"

class HelpCenterView(TemplateView):
    template_name = "help_center.html"