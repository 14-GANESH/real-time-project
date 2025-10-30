from django.urls import path
from . import views

urlpatterns = [
    path('', views.file, name='file'),

    # Auth-related
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Registration
    path('register_student/', views.register_student, name='register_student'),
    path('register_teacher/', views.register_teacher, name='register_teacher'),

    # Dashboards
    path('student_dashboard/', views.student_dashboard, name='student_dashboard'),
    path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),

    # Teacher login
    path('teacher/login/', views.teacher_login_view, name='teacher_login'),

    # Mentor / Mentee listing
    path('mentors/', views.mentorlist, name='mentorlist'),
    path('mentees/', views.mentees, name='mentees'),

    # Assigning mentees
    path('add-mentees/', views.add_mentees, name='add_mentees'),
    path('chat/<int:user_id>/', views.chat, name='chat'),
    path('chat/fetch/<int:user_id>/', views.fetch_messages, name='fetch_messages'),
    path('chat/send/<int:user_id>/', views.send_message, name='send_message'),
    path('chat/send/', views.send_group_message, name='send_group_message'),
    path('chat/messages/', views.fetch_group_messages, name='fetch_group_messages'),
    path('live-session/<int:teacher_id>/', views.start_live_session, name='start_live_session'),
    path('live_session/<int:student_id>/', views.live_session, name='live_session'),
    path('submit-assignment/', views.submit_assignment, name='submit_assignment'),
    path('mentor-shared-files/', views.mentor_shared_files, name='mentor_shared_files'),
    path('shared_assignment/', views.shared_assignment, name='shared_assignment'),
    path('live_session_view/<int:student_id>/', views.live_session_view, name='live_session_view'),
    

]
