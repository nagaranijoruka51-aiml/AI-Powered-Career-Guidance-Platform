from django.urls import path
from . import views

urlpatterns = [


    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('assessment/', views.assessment, name='assessment'),
    path('recommendation/', views.recommendation, name='recommendation'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('resume-builder/', views.resume_builder, name='resume_builder'),
    path('resume-preview/', views.resume_preview, name='resume_preview'),
    path('resume-analyzer/', views.resume_analyzer, name='resume_analyzer'),
    path('career-roadmap/', views.career_roadmap, name='career_roadmap'),
    path('interview-preparation/', views.interview_preparation, name='interview_preparation'),
    path('jobs/', views.jobs, name='jobs'),
    path('contact/', views.contact, name='contact'),
]