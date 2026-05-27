from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-student/', views.add_student, name='add_student'),
    path('mark-attendance/', views.mark_attendance, name='mark_attendance'),
    path('report/<int:student_id>/', views.attendance_report, name='attendance_report'),
    path('search/', views.search_students, name='search_students'),
    path('monthly-report/', views.monthly_report, name='monthly_report'),
    path('chart/', views.attendance_chart, name='attendance_chart'),
]