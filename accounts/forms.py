from django import forms
from .models import User
from .tasks import send_password_reset_mail
from django.template.loader import render_to_string
from django.contrib.auth.forms import UserCreationForm , SetPasswordForm , PasswordResetForm

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["email","password1","password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].help_text = None
        self.fields["password2"].help_text = None
        self.fields["email"].widget.attrs["placeholder"] = "Email Address"
        self.fields["password1"].widget.attrs["placeholder"] = "Enter Password"
        self.fields["password2"].widget.attrs["placeholder"] = "Confirm Password"


class OTPForm(forms.Form):
    otp = forms.CharField(
        label="Verification Code",  
        max_length=6,
        min_length=6,               
        widget=forms.TextInput(
            attrs={
                "class": "form-control text-center", 
                "placeholder": "• • • • • •",        
                "autocomplete": "one-time-code",    
                "inputmode": "numeric",              
                "pattern": "[0-8]*",              
            }
        )
    )
    
class LoginForm(forms.Form):
    email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(
            attrs={
                "placeholder": "name@example.com",
                "autocomplete": "username"
            }
        )
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "Enter your secure password",
                "autocomplete": "current-password"
            }
        )
    )

class CustomPasswordResetForm(PasswordResetForm):
    
    email = forms.EmailField(
        label="Account Email Address",
        widget=forms.EmailInput(
            attrs={
                "placeholder": "name@example.com",
                "autocomplete": "email"
            }
        )
    )
        
    def send_mail(self, subject_template_name, email_template_name, context, from_email, to_email, html_email_template_name = None):
        
        subject = render_to_string(subject_template_name,context)
        message = render_to_string(email_template_name,context)

        send_password_reset_mail.delay(subject,message,from_email,[to_email])
    
class CustomPasswordForm(SetPasswordForm):
    new_password1 = forms.CharField(
        label="New Password",
        widget=forms.PasswordInput(
            attrs={
                "class":"form-control",
                "placeholder":"Enter New Password"
            }
        ),
        help_text=""
    )
    new_password2 = forms.CharField(
        label="Comfirm Password",
        widget=forms.PasswordInput(
            attrs={
                "class":"form-control",
                "placeholder":"Confirm New Password"
            }
        ),
        help_text=""
    )


class EmailForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["email"]

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.exclude(id=self.instance.id).filter(email=email).exists():
            raise forms.ValidationError("Email already exists")
        return email
    
class EmailOtpForm(forms.Form):
    otp = forms.CharField(
        label="",
        max_length=6,
        widget=forms.TextInput(
            attrs={
                "class":"form-control",
                "placeholder":"Enter OTP"
            }
        )
    )