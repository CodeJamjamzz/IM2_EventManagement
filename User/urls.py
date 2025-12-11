from django.urls import path
from .views import IndexView, LoginView
app_name = 'User'

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('account/', LoginView.as_view(), name='login'),
]
