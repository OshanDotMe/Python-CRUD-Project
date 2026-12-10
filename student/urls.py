from django.urls import path
from . import views

urlpatterns = [
  path('add/', views.add_student, name='add_student'),
  path('students/', views.view_students, name='view_students'),
  path('edit-student/<int:id>/', views.edit_students, name='edit_students'),
  path('delete-student/<int:id>/', views.delete_student, name='delete_student'),
]