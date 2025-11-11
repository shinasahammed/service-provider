"""Home_service_provider URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('', views.home,name='home'),
    path('home/', views.home,name='home'),
    path('login/', views.login,name='login'),
    path('user_register/', views.user_register,name='user_register'),
    path('worker_register/', views.worker_register,name='worker_register'),
    path('user_home/', views.user_home,name='user_home'),
    path('master_home/', views.master_home,name='master_home'),
    path('worker_home/', views.worker_home,name='worker_home'),
    path('about/', views.about,name='about'),
    
    path('service/', views.service,name='service'),
    path('edit_service/', views.edit_service,name='edit_service'),
    path('update_service/', views.update_service,name='update_service'),
    path('delete_service/', views.delete_service,name='delete_service'),
    path('worker_request/', views.worker_request,name='worker_request'),
    path('worker_approval/', views.worker_approval,name='worker_approval'),
    path('workers_list/', views.workers_list,name='workers_list'),
    path('membership_fee/', views.membership_fee,name='membership_fee'),
    path('edit_membership_fee/', views.edit_membership_fee,name='edit_membership_fee'),
    path('update_membership_fee/', views.update_membership_fee,name='update_membership_fee'),
    path('acceptorreject_works/', views.acceptorreject_works,name='acceptorreject_works'),
    
    path('service_request/', views.service_request,name='service_request'),
    path('work_approval/', views.work_approval,name='work_approval'),
    path('search_worker/', views.search_worker,name='search_worker'),
    

    path('membership_payment/', views.membership_payment,name='membership_payment'),
    path('payment_list/', views.payment_list,name='payment_list'),
    path('worker_info/', views.worker_info,name='worker_info'),
    path('select_worker/', views.select_worker,name='select_worker'),
    

    path('pending_works/', views.pending_works,name='pending_works'),
    path('completed_works/', views.completed_works,name='completed_works'),
    path('work_details/', views.work_details,name='work_details'),
    path('update_work_status/', views.update_work_status,name='update_work_status'),
    path('work_update/', views.work_update,name='work_update'),
    path('delete_worker/', views.delete_worker,name='delete_worker'),
    path('display_worker/', views.display_worker,name='display_worker'),
    path('my_rating/', views.my_rating,name='my_rating'),
    path('user_review/', views.user_review,name='user_review'),

    path('rating/', views.rating,name='rating'),
    path('profile/', views.profile,name='profile'),
    path('change_password/', views.change_password,name='change_password'),
    path('display_district/', views.display_district,name='display_district'),
    path('sign_out/', views.sign_out,name='sign_out'),
    path('check_username/', views.check_username,name='check_username'),
    path('master_reg/', views.master_reg,name='master_reg'),
]
