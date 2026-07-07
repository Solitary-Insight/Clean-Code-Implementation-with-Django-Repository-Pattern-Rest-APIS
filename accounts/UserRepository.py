from accounts.models import User as UserModel


class UserRepository:      
    
    @staticmethod
    def getUserByEmail(email):
        return UserModel.objects.filter(email=email).first()
        
    @staticmethod
    def createUser(email,password,username):
        user=UserModel(user_name=username,password=password,email=email)
        user.save()
        return user   
            
                
     
            
             