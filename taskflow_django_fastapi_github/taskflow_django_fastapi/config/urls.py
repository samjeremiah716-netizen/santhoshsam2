from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path

def home(request):
    return JsonResponse({"project": "TaskFlow", "message": "Django task API is running.", "tasks": "/api/tasks/", "admin": "/admin/"})

urlpatterns = [path("", home, name="home"), path("admin/", admin.site.urls), path("api/", include("tasks.urls"))]
