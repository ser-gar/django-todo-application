#This snippet of code defines several view functions that handle different actions related to tasks, such as displaying the task list, creating new tasks, updating existing tasks, and deleting tasks. The views interact with the Todo model and uses Django's form handling system to process user input. The views render appropriate templates and redirect users to the task list after successful operations.

from django.shortcuts import render, redirect
from .models import Todo
from .forms import TodoForm


def todo_list(request):
    todos = Todo.objects.all()

    return render(request, 'tasks/todo_list.html', {'todos': todos})

def todo_create(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('todo_list')

    else:
        form = TodoForm()

    return render(request, 'tasks/todo_form.html', {'form': form})

def todo_update(request, pk):
    todo = Todo.objects.get(pk=pk)

    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)

        if form.is_valid():
            form.save()
            return redirect('todo_list')

    else:
        form = TodoForm(instance=todo)

    return render(request, 'tasks/todo_form.html', {'form': form})

def todo_delete(request, pk):
    todo = Todo.objects.get(pk=pk)

    if request.method == 'POST':
        todo.delete()
        return redirect('todo_list')

    return render(request, 'tasks/todo_confirm_delete.html', {'todo': todo})