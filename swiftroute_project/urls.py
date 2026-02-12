from django.urls import path
from booking import views

urlpatterns = [
    # Home Page - Search Interface
    path('', views.index, name='index'),
    
    # Step 2 - Ticket Selection
    path('select/', views.selection, name='selection'),
    
    # Step 3 - Payment and Checkout
    path('pay/', views.payment, name='payment'),
    
    # Step 4 - Booking Confirmation (Success)
    path('done/', views.success, name='success'),
    
    # Passbook - History of all journeys
    path('passbook/', views.history, name='history'),
    
    # Clear Logs Action
    path('passbook/clear/', views.clear_history, name='clear_history'),
]