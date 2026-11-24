#This code defines a Django model for a Todo application. The `Todo` class inherits from `models.Model`, which means it represents a database table. The model has four fields: `title`, `description`, `completed`, and `created_at`. The title stores the task name witha maximum length of 150 characters, while the `description` is a text field that can be left blank. The `completed` field is a boolean that defaults to `False`, indicating whether the task is completed or not. The `created_at` field automatically records the timestamp when a new task is created. The `__str__` method returns the title of the task, and the `Meta` class specifies that tasks should be ordered by their creation date in descending order.
from django.db import models

class Todo(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']

