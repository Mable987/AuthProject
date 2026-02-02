from django.urls import path
from myapp import views

urlpatterns = [
    path ('register/',views.RegistrationAPI.as_view()),
    path('login/',views.LoginAPI.as_view())
]