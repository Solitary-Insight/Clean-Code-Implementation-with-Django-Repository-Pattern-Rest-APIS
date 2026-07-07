from .UserRepository import UserRepository
from .models import User as UserModel

from  .exceptions import UserNotFoundException ,InvalidCredentialsException,DbOperationException,EmailExistException,UsernameExistException

from utils.services.jwt import JwtService
from django.db import IntegrityError

class AuthService:
    def __init__(self):
        self.jwtService=JwtService()
    
    def createUserJwtToken(self ,userObj,expire_minutes=10):
        return self.jwtService.generate_token(userObj,expire_minutes=expire_minutes)
        
    
    def loginUser(self,email,password):
        try:
            user= UserRepository.getUserByEmail(email=email)
            if user is None:
                raise UserNotFoundException()
            if user.password==password:
                
                token = self.createUserJwtToken(userObj={"id":user.id,"email":user.email,"user_name":user.user_name})
                return user,token
            else:
                raise InvalidCredentialsException
        except UserModel.DoesNotExist:
            raise UserNotFoundException()
    
    def signupUser(self,email,password,username):
        try:
            user= UserRepository.createUser(email=email,password=password,username=username)
            print(user)
            return user
            
        except IntegrityError as err:
            error=str(err)
            if 'email' in error:  raise EmailExistException()
            elif 'user_name' in error:  raise UsernameExistException()
            else :  raise DbOperationException(str(err))
            
        