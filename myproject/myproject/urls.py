"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('addmin/',views.admin_half),
    path('admin_half/', views.admin_half,name='admin_half'),
    path('add_dept/',views.add_dept),
    path('dept_del/<int:id>/', views.dept_del, name='dept_del'),
    path('ad-reg/',views.add_reg),
    path('',views.main,),
    path('home/',views.home),#blank path name to show first while opening
    path('stud/',views.stud),
    path('view_dept/',views.view_dept,name='view_dept'),
    path('studreg/',views.studreg),
    path('studentview/', views.student_view),
    path('stud_approve/<int:id>/', views.student_approve),
    path('stud_del/<int:id>', views.stud_del),
    path('stud_edit/', views.stud_edit),
    path('stud_update/<int:ids>/', views.stud_update),
    path('logout/', views.lgout),
    path('login/', views.loginData),
    path('tchr/',views.tchr,name='teacherpro'),
    path('tchrreg/',views.tchrreg),
    path('tchrview/',views.tchr_view),
    path('tchr_approve/<int:id>/', views.tchr_approve),
    path('tchr_del/<int:id>/', views.tchr_del),
    path('tchr_edit/', views.tchr_edit),
    path('tchr_update/<int:idp>/',views.tchr_update),
    path('tchr_stud_view/', views.tchr_stud_view),
]
