import secrets
from .otp_cache import OTPCache
from accounts.tasks import send_otp_mail

class OTPService:

    @staticmethod
    def generate_otp():
        return str(secrets.randbelow(900000)+100000)
    
    @staticmethod
    def verify_otp(user,purpose,entered_otp):
        email = user.email
        otp = OTPCache.otp_get(email,purpose)
        if not otp:
            return {
                "success":False,
                "message":"Otp Expired"
            }
        if entered_otp == otp:
            user.is_active = True
            user.is_verified =True
            user.save(update_fields=["is_active","is_verified"])
            return {
                "success":True,
                "message":"Account Verified"
            }
        return {
            "success":False,
            "message":"invalid otp"
        }
    
    @classmethod
    def resend_otp(cls,user,purpose):
        otp = cls.generate_otp()
        print(otp)
        send_otp_mail.delay(user.email,otp)
        OTPCache.otp_set(user.email,purpose,otp)
        return {
            "success":True,
            "message":"Resend OTP"
        }