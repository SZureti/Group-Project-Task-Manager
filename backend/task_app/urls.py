from django.urls import path
from .views import AllSubTasks, AllTasks, ASubTask, ATask

urlpatterns = [
    path("tasks/", AllTasks.as_view()),
    path("tasks/<int:task_id>/", ATask.as_view()),
    path("subtasks/", AllSubTasks.as_view()),
    path("subtasks/<int:subtask_id>/", ASubTask.as_view()),
]