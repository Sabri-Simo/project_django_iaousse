from django.urls import path
from . import views
urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('game/', views.game, name='game'),
    path('cours/', views.cours, name='cours'),
]
