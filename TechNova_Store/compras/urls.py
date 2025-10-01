from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_produtos, name='lista_produtos'),
    path('adicionar/<int:produto_id>/', views.adicionar_carrinho, name='adicionar_carrinho'),
    path('finalizar/', views.finalizar_compra, name='finalizar_compra'),
    path('limpar/', views.limpar_carrinho, name='limpar_carrinho'),
]