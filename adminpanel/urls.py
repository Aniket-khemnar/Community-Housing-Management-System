from django.urls import path
from . import views

urlpatterns = [
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),

    path('manage-users/', views.manage_users, name='manage_users'),
    path('manage-payments/', views.manage_payments, name='manage_payments'),
    path('manage-complaints/', views.manage_complaints, name='manage_complaints'),
    path('resolve-complaint/<int:complaint_id>/', views.resolve_complaint, name='resolve_complaint'),
    path('manage-visitors/', views.manage_visitors, name='manage_visitors'),

    path('add-resident/', views.add_resident, name='add_resident'),
    path('add-notice/', views.add_notice, name='add_notice'),
    path('view-visitors/', views.view_visitors, name='view_visitors'),
    path('view-complaints/', views.view_complaints, name='view_complaints'),
    path('view-payments/', views.view_payments, name='view_payments'),
    path('edit-user/<int:user_id>/', views.edit_user, name='edit_user'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),

    path('manage-tasks/', views.manage_guard_tasks, name='manage_guard_tasks'),
    path('add-task/', views.add_guard_task, name='add_guard_task'),
    path('complete-task/<int:task_id>/', views.complete_guard_task, name='complete_guard_task'),

    path('make-admin/<int:user_id>/', views.make_admin, name='make_admin'),
    path('remove-admin/<int:user_id>/', views.remove_admin, name='remove_admin'),
]
