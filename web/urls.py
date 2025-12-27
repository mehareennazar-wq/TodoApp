from django.urls import path
from .views import FetchTodo, deleteTodo

urlpatterns = [
    path("", FetchTodo, name="todo"),
    path("delete/<int:todo_id>/", deleteTodo, name="delete"),
   
]
