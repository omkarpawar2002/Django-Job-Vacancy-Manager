from django.urls import path
from .views import ( sign_up,sign_in,sign_out )

urlpatterns = [
    path('signup/',sign_up,name='Sign_Up'),
    path('signin/',sign_in,name='Sign_In'),
    path('signout/',sign_out,name='Sign_Out')
]