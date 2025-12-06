from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add_flight/', views.add_flight, name='add_flight'),
    path('edit_flight/<int:pk>/', views.edit_flight, name='edit_flight'),
    path('delete_flight/<int:pk>/', views.delete_flight, name='delete_flight'),
    
    # Booking Flow
    path('booking_form/<int:pk>/', views.booking_form, name='booking_form'),
    path('booked_flights/', views.booked_flights, name='booked_flights'),
    
    # Cancellation and History
    path('cancel_booking/<int:pk>/', views.cancel_booking, name='cancel_booking'),
    path('history/', views.history, name='history'),
    path('delete_booking_permanent/<int:pk>/', views.delete_booking_permanent, name='delete_booking_permanent'),
    
    path('profile/', views.profile, name='profile'),
    path('support/', views.support, name='support'),
]