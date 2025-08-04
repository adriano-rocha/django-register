from django.urls import path
from app_register import views

urlpatterns = [
   # rota, view responsável, nome de referência
   # ex: usuarios.com
path('', views.home,name='home'),
   # ex: usuarios.com/usuarios
path('users/',views.users,name='list_users') 


]
