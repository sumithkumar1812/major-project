from django.urls import path
from . import views

urlpatterns = [

path('', views.home, name='home'),

path('register/', views.register, name='register'),

path('login/', views.login_view, name='login'),

path('dashboard/', views.dashboard, name='dashboard'),

path('crop-advisory/', views.crop_advisory, name='crop_advisory'),

 path('query/', views.query_page, name='query'),

]