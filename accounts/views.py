from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .serializer import UserSerializer
from utils.services.jwt import JwtService
from .service import AuthService
from .validators import UserCreateValidator,UserLoginValidator
from  .exceptions import BadRequestException

class LoginView(APIView):
      
    
     
     def post(self,request):
        validator=UserLoginValidator(data=request.data)
        if not validator.is_valid():
            return Response({"errors":validator.errors},status.HTTP_400_BAD_REQUEST)
        data = validator.validated_data
        email=data.get('email')
        password=data.get('password')
        
        
        jwt_service=JwtService.getInstance()
        user, token = AuthService(validationService=jwt_service).loginUser(email, password)
        serialized_user=UserSerializer(user).data
        serialized_user["token"]=token
        return Response({"user":serialized_user})
        
class SignUpView(APIView):
     
    
     def post(self,request):
        validator=UserCreateValidator(data=request.data)
        if not validator.is_valid():
            raise BadRequestException(errors=validator.errors)
        data = validator.validated_data
        username=data.get('username')
        email=data.get('email')
        password=data.get('password')
        user=AuthService.getInstance().signupUser(email=email,password=password,username=username)
        serialized_user= UserSerializer(user).data
        return Response({"user":serialized_user})
        