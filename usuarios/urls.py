from django.urls import path
from . import views

from django.contrib import admin
from django.urls import path
from usuarios import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('home/', views.home, name='home'),
]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('cadastro/', views.cadastro_view, name='cadastro'),
    path('logout/', views.logout_view, name='logout'),
    path('sobre/', views.sobre, name='sobre'),
    path('contato/', views.contato, name='contato'),
    path('pedidos/novo/', views.criar_pedido, name='criar_pedido'),
    path('pedidos/editar/<int:id>/', views.editar_pedido, name='editar_pedido'),
    path('pedidos/excluir/<int:id>/', views.excluir_pedido, name='excluir_pedido'),
    path('pedidos/pagamento/<int:id>/', views.pagamento_pix, name='pagamento_pix'),
    path('tumulo/', views.meu_tumulo, name='meu_tumulo'),
]