from .UserRepository import UserRepository
from .models import User as UserModel

from .exceptions import (
    UserNotFoundException,
    InvalidCredentialsException,
    DbOperationException,
    EmailExistException,
    UsernameExistException,
)
from utils.services.jwt import JwtService
from django.db import IntegrityError

default_validation_service=JwtService.getInstance()
default_repo=UserRepository()

class AuthService:
    def __init__(self,validationService=default_validation_service,repo=default_repo):
        self.validationService=validationService
        self.repo=repo

    _instance=None
    
    @classmethod
    def getInstance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    
    def createUserJwtToken(self ,userObj,expire_minutes=10):
        return self.validationService.generate_token(userObj,expire_minutes=expire_minutes)
    
    def comparePasswords(self,entered,found):
        return entered==found
    
    def loginUser(self,email,password):
        try:
            user= self.repo.findByEmail(email=email)
        except Exception as exp :
            raise DbOperationException(str(exp))
        except UserModel.DoesNotExist:
            raise UserNotFoundException()
        if user is None:
                raise UserNotFoundException()
            
        if self.comparePasswords(user.password,password):   # only for demo Use Encrypted password comparsison Even Db shouldnt store real password
                
            token = self.createUserJwtToken(userObj={"id":user.id})
            return user,token
        else:
            raise InvalidCredentialsException
        
        
        
    
    def signupUser(self,email,password,username):
        try:
            user= self.repo.create(email=email,password=password,username=username)
            print(user)
            return user
            
        except IntegrityError as err:
            error=str(err)
            if 'email' in error:  raise EmailExistException()
            elif 'user_name' in error:  raise UsernameExistException()
            else :  raise DbOperationException(str(err))
            
        