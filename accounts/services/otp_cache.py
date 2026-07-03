from django.core.cache import cache

class OTPCache:

    OTP_EXPIRE_TIME = 20

    @staticmethod
    def otp_key(email,purpose):
        return f"otp:{email}:{purpose}"
    
    @classmethod
    def otp_set(cls,email,purpose,otp):
        key = cls.otp_key(email,purpose)
        return cache.set(key,otp,timeout=cls.OTP_EXPIRE_TIME)
    
    @classmethod
    def otp_get(cls,email,purpose):
        key =  cls.otp_key(email,purpose)
        return cache.get(key)
    
    @classmethod
    def otp_delete(cls,email,purpose):
        key = cls.otp_key(email,purpose)
        return cache.delete(key)