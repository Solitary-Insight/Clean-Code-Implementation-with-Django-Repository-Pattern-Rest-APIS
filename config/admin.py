from django.contrib import admin
from accounts.models import User as user_model
# Register your models here.


admin.site.register(user_model)

