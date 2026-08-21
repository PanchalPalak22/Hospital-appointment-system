from django.urls import path
from . import views

urlpatterns = [
    path('doctors/', views.doctor_list_view, name='doctor_list'),
    path('book/<int:doctor_id>/', views.book_appointment_view, name='book_appointment'),
    path('my-appointments/', views.my_appointments_view, name='my_appointments'),
    path('prescription/<int:appointment_id>/', views.add_prescription_view, name='add_prescription'),
]

