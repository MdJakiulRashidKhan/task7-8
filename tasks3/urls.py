
from django.urls import path
from . import views as task3_views

urlpatterns = [
    path('tasks3/', task3_views.task),
    path('registration/', task3_views.registration),
    path('table/', task3_views.table),
]