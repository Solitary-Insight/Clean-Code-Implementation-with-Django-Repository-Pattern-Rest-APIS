from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from utils.AppExceptions import AppExceptions
from .UserRepository import UserRepository


class LoginView(APIView):
     
    
     def post(self,request):
        print("--Hit login api--")
        try:
            user = UserRepository.loginUser(request.data)
            
            return Response({"user":user})
            
        except AppExceptions as excp:
            return Response({"message":excp.message},status=excp.status_code)



class SignUpView(APIView):
     
    
     def post(self,request):
        print("--Hit sinup api--")
        try:
           serialized_user= UserRepository.register(request.data)
           return Response(serialized_user)
            
        except AppExceptions as excp:
            return Response({"message":excp.message},status=excp.status_code)

