from accounts.models import User as UserModel


class UserRepository:
    def __init__(self):
        pass      
    
    def findByEmail(self,email):
        return UserModel.objects.filter(email=email).first()
        
    def create(self,email,password,username):
        user=UserModel(user_name=username,password=password,email=email)
        user.save()
        return user   
            
                
     
            
             