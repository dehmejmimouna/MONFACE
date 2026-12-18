from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout, name='logout'),

    path('profil/', views.profil, name='profil'),
    path('modifier_profil/', views.modifier_profil, name='modifier_profil'),

    path('publication/', views.publication, name='publication'),
    path('like/<int:id>/', views.like_publication, name='like_publication'),

    path('ajouter_ami/<int:id>/', views.ajouter_ami, name='ajouter_ami'),
    path('supprimer_ami/<int:id>/', views.supprimer_ami, name='supprimer_ami'),
]
