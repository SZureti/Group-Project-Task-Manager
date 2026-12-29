from django.conf import settings
from django.db import models


class Task(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default="")
    completed = models.BooleanField(default=False)
    date_started = models.DateField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tasks",
    )

    def __str__(self):
        return self.title


class SubTask(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default="")
    completed = models.BooleanField(default=False)
    date_started = models.DateField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)
    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="subtasks",
    )
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if not self.completed:
            Task.objects.filter(id=self.task_id, completed=True).update(completed=False)
    def __str__(self):
        return f"{self.task.title} -> {self.title}"
