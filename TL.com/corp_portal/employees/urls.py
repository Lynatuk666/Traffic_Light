from django.urls import path
from .views import department_tree, department_employees

urlpatterns = [
    path('', department_tree, name='department_tree'),
    path('departments/<int:department_id>/employees/', department_employees),
]
