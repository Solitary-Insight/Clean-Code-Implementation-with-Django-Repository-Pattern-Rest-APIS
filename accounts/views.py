from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .serializer import UserSerializer
from utils.services.jwt import JwtService
from .service import AuthService
from .validators import UserCreateValidator,UserLoginValidator
from  .exceptions import UserNotFoundException ,InvalidCredentialsException,DbOperationException,UsernameExistException,EmailExistException

class LoginView(APIView):
      
    
     
     def post(self,request):
        validator=UserLoginValidator(data=request.data)
        if not validator.is_valid():
            return Response({"errors":validator.errors},status.HTTP_400_BAD_REQUEST)
        data = validator.validated_data
        email=data.get('email')
        password=data.get('password')
        
        
        try:
            jwt_service=JwtService.getInstance()
            user, token = AuthService(validationService=jwt_service).loginUser(email, password)
            serialized_user=UserSerializer(user).data
            serialized_user["token"]=token
            return Response({"user":serialized_user})
        
        except UserNotFoundException :
            return Response({"message":"User not found for this email"},status=status.HTTP_404_NOT_FOUND)
        except InvalidCredentialsException :
            return Response({"message":"Credentials are not valid."},status=status.HTTP_401_UNAUTHORIZED)
        except  DbOperationException as excp:
            print("[UN-EXPECTED-ERR]",str(excp))
            return Response({"message":"Something went wrong while creating account."},status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class SignUpView(APIView):
     
    
     def post(self,request):
        validator=UserCreateValidator(data=request.data)
        if not validator.is_valid():
            return Response({"errors":validator.errors},status.HTTP_400_BAD_REQUEST)
        data = validator.validated_data
        username=data.get('username')
        email=data.get('email')
        password=data.get('password')
        try:
            user=AuthService.getInstance().signupUser(email=email,password=password,username=username)
            serialized_user= UserSerializer(user).data
            return Response({"user":serialized_user})
            
        except  UsernameExistException as excp:
            return Response({"message":"This Username is already taken"},status=status.HTTP_409_CONFLICT)
        except  EmailExistException as excp:
            return Response({"message":"This Email is already registered"},status=status.HTTP_409_CONFLICT)
        except  DbOperationException as excp:
            print("[UN-EXPECTED-ERR]",str(excp))
            return Response({"message":"Something went wrong while creating account."},status=status.HTTP_500_INTERNAL_SERVER_ERROR)