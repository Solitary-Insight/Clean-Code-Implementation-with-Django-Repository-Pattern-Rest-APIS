from django.db import models
from accounts.models import User


class Todo(models.Model):
    title = models.CharField(max_length=256)
    description = models.CharField(max_length=512)

    completed = models.BooleanField(default=False)

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="todos"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "todos"

    def __str__(self):
        return self.title