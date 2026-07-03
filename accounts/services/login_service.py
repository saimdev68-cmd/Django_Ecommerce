from django.contrib.auth import login , authenticate

class LoginService:

    @staticmethod
    def check_authenticate_user(data,request):
        email = data.get("email")
        password = data.get("password")
        user = authenticate(request,email=email,password=password)
        if not user.is_active:
            return {
                "success":False,
                "message":"Verify Your Account"
            }
        if not user.is_verified:
            return {
                "success":False,
                "message":"Verify Your Account"
            }
        if not user:
            return {
                "success":False,
                "message":"Invalid Email or Password"
            }
        return {
            "success":True,
            "message":"Login Successfully",
            "user":user
        }