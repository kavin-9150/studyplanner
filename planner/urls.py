from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_subject, name='add_subject'),
    path('delete/<int:id>/', views.delete_subject, name='delete_subject'),
    path('generate/', views.generate_timetable, name='generate'),
    path('timetable/', views.timetable, name='timetable'),
]