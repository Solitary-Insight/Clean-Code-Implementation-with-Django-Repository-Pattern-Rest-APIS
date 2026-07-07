from utils.AppExceptions import AppException
from rest_framework import status



class BadRequestException(AppException):
    def __init__(self,errors={} ):
        super().__init__("Some parameters are required.",errors=errors, status=status.HTTP_400_BAD_REQUEST)



class TodoNotFoundException(AppException):
    def __init__(self ):
        super().__init__("Todo not found against provided id", status=status.HTTP_404_NOT_FOUND)

class TodosNotFoundException(AppException):
    def __init__(self ):
        super().__init__("Todos not found for current user", status=status.HTTP_404_NOT_FOUND)

class DbOperationException(AppException):
    def __init__(self ,message="Internal database Error"):
        super().__init__(message=message, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
