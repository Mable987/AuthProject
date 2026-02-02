from django.shortcuts import render
from myapp.models import User
from myapp.serializers import UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed

# Create your views here.


class RegistrationAPI(APIView):
    def post(self,request):
        obj = UserSerializer(data=request.data)
        obj.is_valid(raise_exception=True)
        obj.save()
        return Response({"New user":obj.data})
    
class LoginAPI(APIView):
    def post(self,request):
        uname = request.data['email']
        pswd = request.data['password']

        x = User.objects.filter(email=uname).first()
        if x is None:
            raise AuthenticationFailed("Email not found")
        if not x.check_password(pswd):
            raise AuthenticationFailed("Password not match")
        else:
            return Response({
                "Login": "success"
            })    