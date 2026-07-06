from rest_framework import status

from utils.AppExceptions import AppExceptions
from todos.models import Todo as TodoModel
from .serializer import TodoSerializer
class TodoRepository:
    @staticmethod 
    def saveTodo(data,user):
        title=data.get("title")
        description=data.get("description")
        print('---------USER--------',str(user.email))
        if not title or not description or not user:
           raise AppExceptions("Title and Description of todo is required",status.HTTP_400_BAD_REQUEST)
        todo=TodoModel(title=title,description=description,user=user)
        
        try:
            todo.save()
            serializer=TodoSerializer(todo)
            return serializer.data
        except Exception as ex:
           raise AppExceptions(str(ex),status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    
    @staticmethod
    def updateTodo(data,user,id):
        title=data.get("title")
        description=data.get("description")
        
        if id is None: raise AppExceptions("Please Provide ID of todo to update",status.HTTP_400_BAD_REQUEST)
        if title is None and description is None: raise AppExceptions("Missing title or description to change",status.HTTP_400_BAD_REQUEST)
        try:
            todo=TodoModel.objects.get(id=id,user=user)
            if title : todo.title=title
            if description : todo.description=description
            todo.save()
            serializer=TodoSerializer(todo)
            return serializer.data
            
            
        except TodoModel.DoesNotExist:
            raise AppExceptions("No Such Todo Exists for you. Try with another ID",status.HTTP_400_BAD_REQUEST)
        except Exception as exc:
            raise AppExceptions(str(exc),status.HTTP_500_INTERNAL_SERVER_ERROR)
       
        
            
       
       
    @staticmethod 
    def getTodos(user):        
        try:
            todos=TodoModel.objects.filter(user=user)
            serializer=TodoSerializer(todos,many=True)
            return serializer.data
        except TodoModel.DoesNotExist:
           raise AppExceptions("No todo found for this user!",status.HTTP_404_NOT_FOUND)
        except Exception as ex:
           raise AppExceptions(str(ex),status.HTTP_500_INTERNAL_SERVER_ERROR)
            
    
    @staticmethod 
    def getTodosById(user,id):        
        try:
            todo=TodoModel.objects.get(user=user,id=id)
            serializer=TodoSerializer(todo)
            return serializer.data
        except TodoModel.DoesNotExist:
           raise AppExceptions("No todo found for this user and id!",status.HTTP_404_NOT_FOUND)
        except Exception as ex:
           raise AppExceptions(str(ex),status.HTTP_500_INTERNAL_SERVER_ERROR)
               
    
    @staticmethod
    def deleteTodo(user, id):
        if id is None:
            raise AppExceptions("Please provide the ID of the todo to delete",status.HTTP_400_BAD_REQUEST)
        try:
            todo = TodoModel.objects.get(id=id, user=user)
            todo.delete()

            return {"message": "Todo deleted successfully"}

        except TodoModel.DoesNotExist:
            raise AppExceptions("No such todo exists for you.",status.HTTP_404_NOT_FOUND)

        except Exception as exc:
            raise AppExceptions(str(exc),status.HTTP_500_INTERNAL_SERVER_ERROR)