from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('courses/', views.course_list, name='course_list'),
    path('courses/add/', views.course_create, name='course_create'),
    path('courses/edit/<int:id>/', views.course_update, name='course_update'),
    path('courses/delete/<int:id>/', views.course_delete, name='course_delete'),

    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_create, name='student_create'),
    path('students/edit/<int:id>/', views.student_update, name='student_update'),
    path('students/delete/<int:id>/', views.student_delete, name='student_delete'),

]