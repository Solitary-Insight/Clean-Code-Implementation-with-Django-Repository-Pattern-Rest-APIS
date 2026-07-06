from django.urls import path

from .views import TodoView
urlpatterns = [
    path("",TodoView.as_view(),name="todo" ),
    path("<int:id>", TodoView.as_view(), name="todo-single"),]