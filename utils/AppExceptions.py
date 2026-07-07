class AppException(Exception):
    def __init__(self,message,status,errors={}):
        self.message=message
        self.errors=errors
        self.status_code=status
        print(f"[{self.__class__.__name__}] {self.message}")

