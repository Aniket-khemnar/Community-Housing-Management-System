from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    #For user 
    path('user-dashboard/', views.user_dashboard, name='user_dashboard'),
    path('profile/', views.manage_profile, name='manage_profile'),
    path('my-payments/', views.my_payments, name='my_payments'),
    path('submit-complaint/', views.submit_complaint, name='submit_complaint'),
    path('add-visitor/', views.add_visitor, name='add_visitor'),
    path('user-notices/', views.user_notices, name='user_notices'),
    #For guard
    path('guard-dashboard/', views.guard_dashboard, name='guard_dashboard'),
    path('guard-visitors/', views.guard_visitors, name='guard_visitors'),
    path('guard-mark-exit/<int:visitor_id>/', views.mark_exit, name='guard_mark_exit'),
    path('guard-tasks/', views.guard_tasks, name='guard_tasks'),
    path('guard-tasks-complete/<int:task_id>/', views.mark_task_complete, name='guard_task_complete'),

]
