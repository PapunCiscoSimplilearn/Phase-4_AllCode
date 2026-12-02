from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('welcome/', views.WelcomeView.as_view()),
    path('employee/<int:employee_id>/', views.get_employee),
    path('search/', views.search_employee),
    path('employee-details/', views.employee_details),
    path('home/', views.home_page),
    path('profile/', views.employee_profile),
]



