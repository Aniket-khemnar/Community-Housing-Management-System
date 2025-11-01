from django.urls import path
from . import views

urlpatterns = [
    path('my-visitors/', views.my_visitors, name='my_visitors'),
    path('add-visitor/', views.add_visitor, name='add_visitor'),
    path('edit-visitor/<int:pk>/', views.edit_visitor, name='edit_visitor'),
    path('delete-visitor/<int:pk>/', views.delete_visitor, name='delete_visitor'),
    path('mark-exit/<int:visitor_id>/', views.mark_exit, name='mark_exit'),
]
