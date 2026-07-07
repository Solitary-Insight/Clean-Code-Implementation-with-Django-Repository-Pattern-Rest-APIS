import jwt
from datetime import datetime, timedelta, timezone
from django.conf import settings

from jwt import ExpiredSignatureError, InvalidTokenError
from utils.AppExceptions import AppExceptions
from rest_framework import status

class JwtService:
    def __init__(self):
        self.ALGORITHM = "HS256"
    
    
    
    _instance=None
    
    @classmethod
    def getInstance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    

    def generate_token(self,payload: dict, expire_minutes: int = 120) -> str:
     
        now = datetime.now(timezone.utc)

        jwt_payload = {
            **payload,
            "iat": now,                              
            "exp": now + timedelta(minutes=expire_minutes),  
            "iss": "todo_backend",                    
        }

        return jwt.encode(
            jwt_payload,
            settings.KEY_FOR_JWT,
            algorithm=self.ALGORITHM,
        )

    def verify_token(self,token: str) -> dict:
    
        if token is None:
            
            raise AppExceptions("No Auth token found. Please login first",status.HTTP_401_UNAUTHORIZED)
            
            
        try:
            payload = jwt.decode(
                token,
                settings.KEY_FOR_JWT,
                algorithms=[self.ALGORITHM],
                issuer="todo_backend",
            )

            return payload

        except ExpiredSignatureError:
            raise AppExceptions("Token has expired! Login to continue",status.HTTP_403_FORBIDDEN)

        except InvalidTokenError:
            raise AppExceptions("Token invalid! Login to continue",status.HTTP_401_UNAUTHORIZED)
        except Exception:
            raise AppExceptions("TOKEN Decode Error!",status.HTTP_401_UNAUTHORIZED)