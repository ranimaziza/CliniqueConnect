from django.urls import path
from .views import doctors_list,DoctorListView,doctor_details
from .views import patient_list,DoctorDetailsView
from .views import doctor_create, doctor_update, doctor_delete
from .views import patient_details, patient_create, patient_update, patient_delete , inscription
from .views import speciality_list, speciality_create, speciality_update, speciality_delete
from django.contrib.auth.views import LoginView,LogoutView
app_name='account'
urlpatterns = [

    path('login/',LoginView.as_view(template_name='login.html'),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),
    path('register/',inscription,name='register'),


    path('listDoctors/', doctors_list,name='doctors_list'),
    # url,def ou bien class dans vieaw ,name nom de path ,127.0.0.1:8000/account/list
    path('listPatients/', patient_list,name='Patient_list'),
    path('listDoctorsListView/', DoctorListView.as_view(),name='Doctors_list_listView'),
    path('listPatientsListView/', patient_list,name='Patient_list_ListView'),
    path('details/<int:id>/', doctor_details,name='doctor_details'),
    path('detailView/<int:pk>/', DoctorDetailsView.as_view(),name='DoctorDetailsView'),
    path('doctor/add/', doctor_create,name='doctor_create'),
    path('doctor/update/<int:id>/', doctor_update,name='doctor_update'),
    path('doctor/delete/<int:id>/', doctor_delete,name='doctor_delete'),
    path('patient/add/', patient_create,name='patient_create'),
    path('patient/details/<int:id>/', patient_details,name='patient_details'),
    path('patient/update/<int:id>/', patient_update,name='patient_update'),
    path('patient/delete/<int:id>/', patient_delete,name='patient_delete'),
    path('speciality/', speciality_list,name='speciality_list'),
    path('speciality/add/', speciality_create,name='speciality_create'),
    path('speciality/update/<int:id>/', speciality_update,name='speciality_update'),
    path('speciality/delete/<int:id>/', speciality_delete,name='speciality_delete'),
]