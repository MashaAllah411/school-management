from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate
from .models import *
from .serializer import *

class authenticationview(APIView):

    def post(self,request):

        new_user=user(username=request.data['username'],is_superuser=request.data['is_superuser'])

        new_user.set_password(request.data['password'])

        new_user.save()

        return Response("new user created")
    
class loginauthview(APIView):

    def post(self,request):

        """user_verification=authenticate(username=request.data['username'],password=request.data['password'])

        if user_verification==None:

            return Response("username or password are incorrect")
        else:

            return Response("valid user")"""
        
        user_data=lodin_serializer(data=request.data)

        if user_data.is_valid():

            return Response(user_data.validated_data)
        
        else:

            return Response(user_data.errors)
        





