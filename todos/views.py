from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

from utils.AppExceptions import AppExceptions
from .middleware.jwt_auth import JwtAuthentication
from todos.TodosRepository import TodoRepository

class TodoView(APIView):
    
    authentication_classes = [
        JwtAuthentication
    ]
    
    def post(self,request):
        try:
            todo_serialized=TodoRepository.saveTodo(request.data,request.user)
            return Response(todo_serialized)
        except AppExceptions as exc:
            return Response({"message":exc.message},exc.status_code)
        
        
        
        
    def get(self,request,id=None):
        try:
            if id is None:
                todos_serialized=TodoRepository.getTodos(request.user)
                return Response(todos_serialized)
            else: 
                todos_serialized=TodoRepository.getTodosById(request.user,id)
                return Response(todos_serialized)
        except AppExceptions as exc:
            return Response({"message":exc.message},exc.status_code)
    
    

    def put(self, request, id):
        try:
            todos_serialized=TodoRepository.updateTodo(request.data,request.user,id)
            return Response(todos_serialized)
        except AppExceptions as exc:
            return Response({"message":exc.message},exc.status_code)
        
    
    def delete(self, request, id):
        try:
            delete_response=TodoRepository.deleteTodo(request.user,id)
            return Response(delete_response)
        except AppExceptions as exc:
            return Response({"message":exc.message},exc.status_code)
        