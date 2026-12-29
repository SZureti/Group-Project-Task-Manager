from django.shortcuts import get_object_or_404
from rest_framework import status as s
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import SubTask, Task
from .serializers import SubTaskSerializer, TaskSerializer


class AllTasks(APIView):
    def get(self, request):
        tasks = Task.objects.filter(user=request.user).order_by("id")
        serializer = TaskSerializer(tasks, many=True, context={"request": request})  # <-- passes context
        return Response(serializer.data)

    def post(self, request):
        serializer = TaskSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response(serializer.data, status=s.HTTP_201_CREATED)


class ATask(APIView):
    def get_task(self, request, task_id):
        return get_object_or_404(Task, id=task_id, user=request.user)

    def get(self, request, task_id):
        task = self.get_task(request, task_id)
        return Response(TaskSerializer(task, context={"request": request}).data)

    def patch(self, request, task_id):  # <-- handles PATCH
        task = self.get_task(request, task_id)
        serializer = TaskSerializer(task, data=request.data, partial=True, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, task_id):
        self.get_task(request, task_id).delete()
        return Response(status=s.HTTP_204_NO_CONTENT)


class AllSubTasks(APIView):
    def get(self, request):
        subtasks = SubTask.objects.filter(task__user=request.user).order_by("id")
        serializer = SubTaskSerializer(subtasks, many=True, context={"request": request})
        return Response(serializer.data)

    def post(self, request):
        serializer = SubTaskSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=s.HTTP_201_CREATED)


class ASubTask(APIView):
    def get_subtask(self, request, subtask_id):
        return get_object_or_404(SubTask, id=subtask_id, task__user=request.user)

    def get(self, request, subtask_id):
        subtask = self.get_subtask(request, subtask_id)
        return Response(SubTaskSerializer(subtask, context={"request": request}).data)

    def patch(self, request, subtask_id):
        subtask = self.get_subtask(request, subtask_id)
        serializer = SubTaskSerializer(subtask, data=request.data, partial=True, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, subtask_id):
        self.get_subtask(request, subtask_id).delete()
        return Response(status=s.HTTP_204_NO_CONTENT)