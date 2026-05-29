from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('register/', views.register_student, name='register'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('login/', views.login_user, name='login'),

    path('logout/', views.logout_user, name='logout'),

    path('edit/<int:id>/', views.update_student, name='edit_student'),

    path('delete/<int:id>/', views.delete_student, name='delete_student'),

]