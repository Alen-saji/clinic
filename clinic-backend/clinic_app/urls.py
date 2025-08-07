from django.urls import path
from .views import (
    CustomAuthToken, UserProfile, DoctorList, AppointmentCreate, AppointmentList
)

urlpatterns = [
    path('login/', CustomAuthToken.as_view(), name='login'),
    path('profile/', UserProfile.as_view(), name='profile'),
    path('doctors/', DoctorList.as_view(), name='doctor-list'),
    path('appointments/create/', AppointmentCreate.as_view(), name='appointment-create'),
    path('appointments/', AppointmentList.as_view(), name='appointment-list'),
]
