from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('home/', views.home, name='home'),
    path('lancarNotas/', views.lancarSelecao, name='lancarNotas'),
    path('selecoes/', views.selecoes, name='selecoes'),
   path(
    'excluirSelecionadas/',
    views.excluirSelecionadas,
    name='excluirSelecionadas'
),
    path('brasil/', views.brasil, name='brasil'),
    path('argentina/', views.argentina, name='argentina'),
    path('franca/', views.franca, name='franca'),
    path('espanha/', views.espanha, name='espanha'),
    path('alemanha/', views.alemanha, name='alemanha'),
    path('portugal/', views.portugal, name='portugal'),
    path('inglaterra/', views.inglaterra, name='inglaterra'),
    path('mexico/', views.mexico, name='mexico'),
    path('eua/', views.eua, name='eua'),
    path('canada/', views.canada, name='canada'),
    path('japao/', views.japao, name='japao'),
    path('holanda/', views.holanda, name='holanda'),
]
