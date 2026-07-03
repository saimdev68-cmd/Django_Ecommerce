from django.urls import path
from .views import (
    SignUpView ,
    OtpVerifyView,
    LoginView,
    LogoutView,
    ResendOtpView,
    PasswordresetView,
    PasswordresetdoneView,
    PasswordresetconfirmView,
    PasswordresetCompleteView,
    EmailUpdateView , 
    EmailOtpVerifyView,
    EmailResendOtpView,
    PasswordchangeView,
    PasswordchangeDoneView
)
from . import views

urlpatterns = [
    path("signup/",views.SignUpView.as_view(),name="signup"),
    path("verify-otp/",views.OtpVerifyView.as_view(),name="verify_otp"),
    path("login/",views.LoginView.as_view(),name="login"),
    path("logout/",views.LogoutView.as_view(),name="logout"),
    path("resend-otp/",views.ResendOtpView.as_view(),name="resend_otp"),
    path("password-reset/",views.PasswordresetView.as_view(),name="password_reset"),
    path("password-reset/done/",views.PasswordresetdoneView.as_view(),name="password_reset_done"),
    path('password-reset/<uidb64>/<token>/',views.PasswordresetconfirmView.as_view(),name='password_reset_confirm'),
    path("password-reset/complete/",PasswordresetCompleteView.as_view(),name="password_reset_complete"),
    path("email-update/",EmailUpdateView.as_view(),name="email_update"),
    path("email/otp-verify/",EmailOtpVerifyView.as_view(),name="email_otp_verify"),
    path("email/resend-otp/",EmailResendOtpView.as_view(),name="email_resend_otp"),
    path("password/change/",PasswordchangeView.as_view(),name="password_change"),
    path('password/change/done/',PasswordchangeDoneView.as_view(),name="password_change_done")
]