from django.urls import path
from .views import TaskListCreate,TaskRetrieveUpdateDestroy

urlpatterns = [
    path('tasks/', TaskListCreate.as_view(), name='tasks-list'),
    path('tasks/<int:pk>/', TaskRetrieveUpdateDestroy.as_view(), name='tasks-detail'),
]