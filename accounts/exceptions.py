from utils.AppExceptions import AppException
from rest_framework import status


class InvalidCredentialsException(AppException):
    def __init__(self ):
        super().__init__("Credentials are not valid.", status=status.HTTP_401_UNAUTHORIZED)

class BadRequestException(AppException):
    def __init__(self,errors={} ):
        super().__init__("Some parameters are required.",errors=errors, status=status.HTTP_400_BAD_REQUEST)



class UserNotFoundException(AppException):
    def __init__(self ):
        super().__init__("User not found for this email", status=status.HTTP_404_NOT_FOUND)


class UsernameExistException(AppException):
    
    def __init__(self ):
        super().__init__("This Username is already taken", status=status.HTTP_409_CONFLICT)





class EmailExistException(AppException):
    def __init__(self ):
        super().__init__("This Email is already registered", status=status.HTTP_409_CONFLICT)


class DbOperationException(AppException):
    def __init__(self ,message="Internal database Error"):
        super().__init__(message="Internal Server Error", status=status.HTTP_500_INTERNAL_SERVER_ERROR)

