from django.urls import path
from monface_app import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profil/', views.profil, name='profil'),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout, name='logout'),
    path('publication/', views.publication, name='publication'),
    path('like/<int:id>/', views.like_publication, name='like_publication'),
    path('profil/', views.profil, name='profil'),
    path('modifier_profil/', views.modifier_profil, name='modifier_profil'),
]
