
from todos.models import Todo as TodoModel

class TodoRepository:
    @staticmethod 
    def create(title,description,user):
        todo=TodoModel(title=title,description=description,user=user)
        todo.save()
        return todo  
    
    @staticmethod
    def update(title,description,user,todo_id):
        todo=TodoModel.objects.get(id=todo_id,user=user)
        if title : todo.title=title
        if description : todo.description=description
        todo.save()
        return todo    
                   
    @staticmethod 
    def getTodos(user):        
        todos=TodoModel.objects.filter(user=user)
        return todos
           
    @staticmethod 
    def getTodoById(user,todo_id):        
        todo=TodoModel.objects.get(user=user,id=todo_id)
        return todo
               
    @staticmethod
    def delete(user, id):
        todo = TodoModel.objects.get(id=id, user=user)
        todo.delete()
        return todo