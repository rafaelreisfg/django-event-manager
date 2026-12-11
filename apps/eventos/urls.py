from django.urls import path
from . import views


urlpatterns = [
    path('',views.home, name='home'),
    path('novoEvento',views.novo_evento, name='novo_evento'),
    path('novoEventoSucesso',views.novo_evento_sucesso, name='novo_evento_sucesso')
]