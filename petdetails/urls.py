from django.urls import path
from .import views


urlpatterns = [
    path('insert/',views.insertpet,name='inserturl'),
    path('select/',views.selectpet,name='selecturl'),
    path('update/<int:id>/', views.update, name='updateurl'),
    path('delete/<int:id>/', views.delete, name='deleteurl'),
    path('home/', views.home, name='home'),
    path('login/',views.loginpage,name='loginurl'),
    path('register/',views.registerpage,name='registerurl'),
    path('logout/', views.logoutpage, name='logouturl'),
]