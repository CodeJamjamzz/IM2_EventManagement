from django.urls import path
from CreateEvent import views

app_name = 'CreateEvent'

urlpatterns = [
    path('display_available_events/', views.Display_Events.as_view(), name='display_available_events'),
    path('<int:event_id>/attend/', views.AttendEventView.as_view(), name='AttendEvent'),
]