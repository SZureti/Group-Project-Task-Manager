from rest_framework.test import APITestCase
from user_app.models import User
from .models import SubTask, Task


class BaseTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user("alice", "alice@example.com", "pw-for-tests")
        self.other = User.objects.create_user("bob", "bob@example.com", "pw-for-tests")
        self.task = Task.objects.create(title="Mine", user=self.user)
        self.other_task = Task.objects.create(title="Theirs", user=self.other)
        self.client.force_authenticate(self.user)

    def task_url(self, task):
        return f"/api/v1/tasks/{task.id}/"

    def subtask_url(self, subtask):
        return f"/api/v1/subtasks/{subtask.id}/"


class TaskTests(BaseTest):
    def test_create_task_belongs_to_logged_in_user(self):
        res = self.client.post("/api/v1/tasks/", {"title": "New"}, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertEqual(Task.objects.get(id=res.data["id"]).user, self.user)

    def test_list_shows_only_my_tasks(self):
        res = self.client.get("/api/v1/tasks/")
        self.assertEqual([t["id"] for t in res.data], [self.task.id])

    def test_view_update_delete_task(self):
        url = self.task_url(self.task)
        self.assertEqual(self.client.get(url).status_code, 200)
        res = self.client.patch(url, {"title": "Renamed"}, format="json")
        self.assertEqual(res.data["title"], "Renamed")
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertFalse(Task.objects.filter(id=self.task.id).exists())


class SubTaskTests(BaseTest):
    def test_create_view_update_delete_subtask(self):
        res = self.client.post("/api/v1/subtasks/", {"task": self.task.id, "title": "S"}, format="json")
        self.assertEqual(res.status_code, 201)
        url = f"/api/v1/subtasks/{res.data['id']}/"
        self.assertEqual(self.client.get(url).status_code, 200)
        res = self.client.patch(url, {"title": "Renamed"}, format="json")
        self.assertEqual(res.data["title"], "Renamed")
        self.assertEqual(self.client.delete(url).status_code, 204)


class AuthorizationTests(BaseTest):
    def test_logged_out_user_is_rejected(self):
        self.client.force_authenticate(None)
        self.assertEqual(self.client.get("/api/v1/tasks/").status_code, 401)
        self.assertEqual(self.client.get("/api/v1/subtasks/").status_code, 401)

    def test_cannot_touch_another_users_task(self):
        url = self.task_url(self.other_task)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.patch(url, {"title": "X"}, format="json").status_code, 404)
        self.assertEqual(self.client.delete(url).status_code, 404)

    def test_cannot_touch_another_users_subtask(self):
        subtask = SubTask.objects.create(title="S", task=self.other_task)
        url = self.subtask_url(subtask)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.patch(url, {"title": "X"}, format="json").status_code, 404)
        self.assertEqual(self.client.delete(url).status_code, 404)
        self.assertEqual(self.client.get("/api/v1/subtasks/").data, [])

    def test_cannot_add_subtask_to_another_users_task(self):
        res = self.client.post("/api/v1/subtasks/", {"task": self.other_task.id, "title": "S"}, format="json")
        self.assertEqual(res.status_code, 400)
        self.assertFalse(self.other_task.subtasks.exists())

    def test_cannot_move_subtask_to_another_users_task(self):
        subtask = SubTask.objects.create(title="S", task=self.task)
        res = self.client.patch(self.subtask_url(subtask), {"task": self.other_task.id}, format="json")
        self.assertEqual(res.status_code, 400)


class CompletionTests(BaseTest):
    def complete(self, task):
        return self.client.patch(self.task_url(task), {"completed": True}, format="json")

    def assertCompleted(self, expected):
        self.task.refresh_from_db()
        self.assertEqual(self.task.completed, expected)

    def test_task_without_subtasks_can_be_completed(self):
        self.assertEqual(self.complete(self.task).status_code, 200)
        self.assertCompleted(True)

    def test_task_with_all_subtasks_done_can_be_completed(self):
        SubTask.objects.create(title="S", task=self.task, completed=True)
        self.assertEqual(self.complete(self.task).status_code, 200)
        self.assertCompleted(True)

    def test_task_with_open_subtask_is_rejected(self):
        SubTask.objects.create(title="S", task=self.task)
        res = self.complete(self.task)
        self.assertEqual(res.status_code, 400)
        self.assertIn("completed", res.data)
        self.assertCompleted(False)

    def test_adding_open_subtask_reopens_task(self):
        self.complete(self.task)
        self.client.post("/api/v1/subtasks/", {"task": self.task.id, "title": "S"}, format="json")
        self.assertCompleted(False)

    def test_reopening_subtask_reopens_task(self):
        subtask = SubTask.objects.create(title="S", task=self.task, completed=True)
        self.complete(self.task)
        self.client.patch(self.subtask_url(subtask), {"completed": False}, format="json")
        self.assertCompleted(False)

    def test_moving_open_subtask_reopens_new_task(self):
        first = Task.objects.create(title="First", user=self.user)
        subtask = SubTask.objects.create(title="S", task=first)
        self.complete(self.task)
        self.client.patch(self.subtask_url(subtask), {"task": self.task.id}, format="json")
        self.assertCompleted(False)


class CascadeTests(BaseTest):
    def test_deleting_task_deletes_subtasks(self):
        SubTask.objects.create(title="S", task=self.task)
        self.client.delete(self.task_url(self.task))
        self.assertEqual(SubTask.objects.count(), 0)

    def test_deleting_user_deletes_tasks_and_subtasks(self):
        SubTask.objects.create(title="S", task=self.task)
        self.user.delete()
        self.assertFalse(Task.objects.filter(title="Mine").exists())
        self.assertEqual(SubTask.objects.count(), 0)
