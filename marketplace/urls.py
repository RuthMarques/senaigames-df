# urls exclusivas do aplicativo crud_base
from django.urls import path
from . import views
urlpatterns=[
   path('',views.index,name='index'),
   path('painel/',views.painel,name='painel'),
   path('membro/', views.membro, name='membro'),
   path('tecnologias/', views.tecnologias, name='tecnologias')
]