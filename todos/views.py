from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializer import TodoSerializer
from .validators import TodoCreateValidator
from todos.models import Todo as TodoModel
from .exceptions import DbOperationException,TodosNotFoundException,BadRequestException,TodoNotFoundException

from .middleware.jwt_auth import JwtAuthentication
from todos.TodosRepository import TodoRepository

class TodoView(APIView):
    
    authentication_classes = [
        JwtAuthentication
    ]
    
    def post(self,request):
       
        validator = TodoCreateValidator(data=request.data)
        if not validator.is_valid():
            raise BadRequestException(errors=validator.errors)
        data=validator.validated_data 
        title=data.get("title")
        description=data.get("description")
        try:
            todo=TodoRepository.create(title=title,description=description,user=request.user)
            serialized_todo=TodoSerializer(todo).data
            print(serialized_todo)
            return Response(serialized_todo)
        except Exception as ex:
            raise DbOperationException(str(ex))
        
        
        
        
    def get(self,request,id=None):
        try:            
            # HANDLE CASE ALL TODOS OR SPECIFIC TODO 
            todos = (TodoRepository.getTodos(user=request.user) if id is None
                     else TodoRepository.getTodoById(user=request.user, todo_id=id)
                    )
            serializer=TodoSerializer(todos,many=(id==None))
            return Response(serializer.data)
        except TodoModel.DoesNotExist:
               if id is None: return Response([])
               else: raise TodoNotFoundException()
        except Exception as ex:
           raise DbOperationException(message=str(ex))
      
    
    

    def put(self, request, id):
        title=request.data.get("title")
        description=request.data.get("description")
        if id is None: return Response({"message":"Please Provide ID of todo to update"},status.HTTP_400_BAD_REQUEST)
        if title is None and description is None: return Response({"message":"Missing title or description to change"},status.HTTP_400_BAD_REQUEST)

        try:
            todo=TodoRepository.update(title=title,description=description,user=request.user,todo_id=id)
            serialized_data=TodoSerializer(todo).data
            return Response(serialized_data)
        except TodoModel.DoesNotExist:
            raise TodoNotFoundException()
        
        except Exception as exc:
            raise DbOperationException(message=str(exc))
        
    
    def delete(self, request, id):
        if id is None:
            return Response({"message":"Please provide the ID of the todo to delete"},status.HTTP_400_BAD_REQUEST)
        try:            
            todo=TodoRepository.delete(request.user,id)
            return Response({"message":"Your Todo has been deleted"})
        except TodoModel.DoesNotExist:
            raise TodoNotFoundException()
        except Exception as exc:
            raise DbOperationException(message=str(exc))
