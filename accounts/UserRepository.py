from accounts.models import User as UserModel


class UserRepository:
    def __init__(self):
        pass      
    
    def findByEmail(email):
        return UserModel.objects.filter(email=email).first()
        
    def create(email,password,username):
        user=UserModel(user_name=username,password=password,email=email)
        user.save()
        return user   
            
                
     
            
             