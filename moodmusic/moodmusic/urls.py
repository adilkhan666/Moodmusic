from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from moodmusic import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('login/', auth_views.LoginView.as_view(template_name='moodmusic/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    path('analyze/', views.analyze, name='analyze'),
    path('history/', views.history, name='history'),
    path('tz/', views.tz_view, name='tz'),
    path('api/chat/', views.chat_api, name='chat_api'),
]
