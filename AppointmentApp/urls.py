from django.urls import path
from .views import welcome
from .views import appointment_list, appointment_details, appointment_create, appointment_update, appointment_delete

urlpatterns = [
    path('welcome/', welcome,name='Appointment_welcome'),
    #127.0.0.1:8000/appointment/welcome
        # ---- CRUD Appointment ----
    path('list/', appointment_list,name='appointment_list'),
    path('add/', appointment_create,name='appointment_create'),
    path('details/<int:id>/', appointment_details,name='appointment_details'),
    path('update/<int:id>/', appointment_update,name='appointment_update'),
    path('delete/<int:id>/', appointment_delete,name='appointment_delete'),
]