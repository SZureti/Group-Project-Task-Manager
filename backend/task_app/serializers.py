from rest_framework.serializers import ModelSerializer, ValidationError
from .models import SubTask, Task


class SubTaskSerializer(ModelSerializer):
    class Meta:
        model = SubTask
        fields = ["id", "task", "title", "description", "completed", "date_started", "due_date"]

    def get_fields(self):
        fields = super().get_fields()
        # Only your own tasks are valid choices
        fields["task"].queryset = Task.objects.filter(user=self.context["request"].user)
        return fields


class TaskSerializer(ModelSerializer):
    subtasks = SubTaskSerializer(many=True, read_only=True)

    class Meta:
        model = Task
        fields = ["id", "title", "description", "completed", "date_started", "due_date", "subtasks"]

    def validate_completed(self, value):
        if value and self.instance and self.instance.subtasks.filter(completed=False).exists():
            raise ValidationError("Complete all sub-tasks first.")
        return value