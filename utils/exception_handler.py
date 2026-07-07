# utils/exception_handler.py

from rest_framework.views import exception_handler
from rest_framework.response import Response
from utils.AppExceptions import AppException

def app_exception_handler(exc, context):

    if isinstance(exc, AppException):
        response_data={
            "success": False,
            "message": exc.message
        }
        if exc.errors:response_data["errors"]=exc.errors
        return Response(
            response_data,
            status=exc.status_code
        )

    return exception_handler(exc, context)