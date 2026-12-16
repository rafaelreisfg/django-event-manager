from django.urls import path
from . import views


urlpatterns = [
    path('',views.home, name='home'),
    path('novoEvento',views.novo_evento, name='novo_evento'),
    path('novoEventoSucesso',views.novo_evento_sucesso, name='novo_evento_sucesso'),
    path('alterarEvento/<int:codigo_evento>',views.alterar_evento, name='alterar_evento'),
    path('alterarEventoSucesso',views.alterar_evento_sucesso, name='alterar_evento_sucesso'),
    path('excluirEvento/<int:codigo_evento>',views.excluir_evento, name='excluir_evento'),
]