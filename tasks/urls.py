#This code defines the URL patterns for the tasks application in a Django project. It maps URL paths to their corresponding view functions for displaying the task list, viewing individual tasks, creating new tasks, updating existing tasks and deleting tasks. Each URL is assigned a descriptive name, allowing it to be referenced easily in templates and other parts of the application.

from django.urls import path
from . import views

urlpatterns = [
    path('', views.todo_list, name='todo_list'),
    path('new/', views.todo_create, name='todo_create'),
    path('<int:pk>/edit/', views.todo_update, name='todo_update'),
    path('<int:pk>/delete/', views.todo_delete, name='todo_delete'),
]