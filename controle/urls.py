from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('accounts/login/', views.login_view, name='login'),

    path('veiculos/', views.lista_veiculos, name='lista_veiculos'),
    path('veiculos/cadastrar/', views.cadastrar_veiculo, name='cadastrar_veiculo'),
    path('veiculos/editar/<int:id>/', views.editar_veiculo, name='editar_veiculo'),
    path('veiculos/excluir/<int:id>/', views.excluir_veiculo, name='excluir_veiculo'),

    path('manutencoes/', views.lista_manutencoes, name='lista_manutencoes'),
    path('manutencoes/cadastrar/', views.cadastrar_manutencao, name='cadastrar_manutencao'),
    path('manutencoes/editar/<int:id>/', views.editar_manutencao, name='editar_manutencao'),
    path('manutencoes/excluir/<int:id>/', views.excluir_manutencao, name='excluir_manutencao'),
    path('manutencoes/detalhe/<int:id>/', views.detalhe_manutencao, name='detalhe_manutencao'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
