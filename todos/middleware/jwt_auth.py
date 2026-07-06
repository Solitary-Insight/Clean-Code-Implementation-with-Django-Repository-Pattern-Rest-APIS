from rest_framework.response import Response
from rest_framework.authentication import BaseAuthentication
from utils.services.jwt import JwtService
from utils.AppExceptions import AppExceptions
from rest_framework.exceptions import AuthenticationFailed
from accounts.models import User as UserModel
class JwtAuthentication(BaseAuthentication):
    
     def authenticate(self,request):
         
        print("---------------_CALLING MIDDLEWARE_---------------")
        token=request.headers.get("Authorization")
        
        try:          
            payload=JwtService.verify_token(token)
            user_id=payload["id"]
            if not user_id:
                raise AuthenticationFailed("Invalid Token!")
            else:
                user=UserModel.objects.get(id=user_id)
                return (user ,token)
                
        except UserModel.DoesNotExist:
            raise AuthenticationFailed("User account do not exist")    
        except AppExceptions as exc:
            raise AuthenticationFailed(exc.message)
        
             