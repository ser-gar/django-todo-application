# This code defines a Django ModelForm for creating and updating tasks in the Todo application. It automatically generates form fields based on the Todo model, allowing users to enter a task title, description and completion status. Custom validation ensures that the title is not empty or made up of whitespace only, preventing invalid task submissions and maintaining data integrity.
    
from django import forms
from .models import Todo


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'description', 'completed']

    def clean_title(self):
        title = self.cleaned_data['title']

        if not title.strip():
            raise forms.ValidationError("Title cannot be empty.")

        return title