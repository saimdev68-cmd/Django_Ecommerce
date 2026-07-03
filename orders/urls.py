from django.urls import path
from . import views

urlpatterns = [
    path("checkout/", views.OrderDeliveryView.as_view(), name="checkout"),
    path("review/", views.ReviewView.as_view(), name="order_review"),
    path("payment/", views.PaymentView.as_view(), name="order_payment"),
    path("success/", views.OrderSuccessView.as_view(), name="success"),
    path("orders/", views.OrderListView.as_view(), name="order_list"),
    path("orders/<str:order_number>/", views.OrderDetailView.as_view(), name="order_detail"),
    path(
        "order/thanks/<slug:order_number>/",
        views.LastOrderView.as_view(),
        name="last_order",
    ),
    path("track-order/",views.TrackOrderView.as_view(),name="track_order"),
    path("help_center/",views.HelpCenterView.as_view(),name="help_center")
]