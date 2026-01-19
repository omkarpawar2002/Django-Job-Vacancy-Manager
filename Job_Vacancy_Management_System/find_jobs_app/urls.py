from django.urls import path
from .views import ( add_jobs,display_jobs,update_jobs,delete_jobs )

urlpatterns = [
    path('add_jobs/',add_jobs,name='Add_Jobs'),
    path('display_jobs/',display_jobs,name='Display_Jobs'),
    path('update_jobs/<int:pk>/',update_jobs,name='Update_Jobs'),
    path('delete_jobs/<int:pk>/',delete_jobs,name='Delete_Jobs')
]