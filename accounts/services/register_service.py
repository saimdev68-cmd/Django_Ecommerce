from accounts.models import User
from .otp_service import OTPService
from .otp_cache import OTPCache
from accounts.tasks import send_otp_mail

class RegisterService:

    @staticmethod
    def create_new_user(data):
        email = data.get("email")
        password = data.get("password1")
        otp = OTPService.generate_otp()
        user = User.objects.create_user(
            email=email,
            password=password,
            is_active=False,
            is_verified=False
        )
        OTPCache.otp_set(email,"signup",otp)
        print(otp)
        send_otp_mail.delay(email,otp)
        return {
            "success":True,
            "message":"OTP sent successfully. Please verify your account.",
            "user_id":user.id
        }