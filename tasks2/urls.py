
from django.urls import path
from . import views as task2_views


urlpatterns = [
    path('tasks2/', task2_views.task),
]