from rest_framework import status
from utils.AppExceptions import AppExceptions
from accounts.models import User as UserModel
from django.db import IntegrityError
from .serializer import UserSerializer
from utils.services.jwt import JwtService


class UserRepository:
    def __init__(self):
         pass
     
    @staticmethod
    def createUserJwtToken(user,expire_minutes=10):
        return JwtService.generate_token({"id":user["id"]},expire_minutes=expire_minutes)
        
         
     
     
     
    @staticmethod
    def loginUser(data):
        email=data.get('email')
        password=data.get('password')

        if email is None or password is None:
            raise AppExceptions("Email and Passwoord are required!",status.HTTP_400_BAD_REQUEST)   
        
        try:
            user=UserModel.objects.get(email=email)
            serializer = UserSerializer(user)
            if user.password==password:
                json_user=serializer.data
                token=UserRepository.createUserJwtToken(json_user)
                json_user["token"]=token
                return json_user
            else:
                raise AppExceptions("Credentials Mismatched!",status.HTTP_401_UNAUTHORIZED) 
                
        except UserModel.DoesNotExist:
            raise AppExceptions("No Such user exists!",status.HTTP_404_NOT_FOUND) 
        
        
    @staticmethod
    def register(data):
        username=data.get('username')
        email=data.get('email')
        password=data.get('password')
        print("email---",email)
        if username is None or  email is None or password is None:
            raise AppExceptions("Username, Email and Passwoord are required!",status.HTTP_400_BAD_REQUEST)   
        
        try:
            user=UserModel(user_name=username,password=password,email=email)
            user.save()
            
            serializer = UserSerializer(user)
            return serializer.data      
            
                
        except IntegrityError as err:
            error=str(err)
            if 'users.email' in error:  raise AppExceptions("This email is already registered!",status.HTTP_409_CONFLICT)
            elif 'users.user_name' in error:  raise AppExceptions("This username already Exist! take another user name",status.HTTP_409_CONFLICT)
            else :  raise AppExceptions("Database ERROR ",status.HTTP_500_INTERNAL_SERVER_ERROR)
            
            
             