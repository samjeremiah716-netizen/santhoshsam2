from django.test import TestCase
from rest_framework.test import APIClient
from .models import Task

class TaskApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_and_list_task(self):
        response = self.client.post("/api/tasks/", {"title": "Test task", "description": "A test", "completed": False}, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Task.objects.count(), 1)
        response = self.client.get("/api/tasks/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data[0]["title"], "Test task")
