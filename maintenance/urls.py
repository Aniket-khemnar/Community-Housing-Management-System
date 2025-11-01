from django.urls import path
from . import views

urlpatterns = [
   path('', views.payment_list, name='payment_list'),
    path('my/', views.my_payments, name='my_payments'),
    path('add/', views.add_payment, name='add_payment'),
    path('edit/<int:payment_id>/', views.edit_payment, name='edit_payment'),
    path('delete/<int:pk>/', views.delete_payment, name='delete_payment'),
]
