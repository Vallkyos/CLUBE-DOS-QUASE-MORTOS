from django.shortcuts import render, redirect, get_object_or_404
from django.http.response import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as login_django
from django.contrib import messages

from .models import Pedido
from .forms import PedidoForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .forms import PedidoForm, CadastroForm, LoginForm

import os
from django.conf import settings
from django.shortcuts import render

from django.contrib import messages

def home(request):
    return render(request, 'usuarios/sobre.html')

def cadastro_view(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST) 
        if form.is_valid():
            form.save()
            messages.success(request, 'Cadastro realizado com sucesso!')
            return redirect('login')
    else:
        form = CadastroForm() 
    return render(request, 'usuarios/cadastro.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST) 
        if form.is_valid():
            usuario = form.get_user()
            login(request, usuario)
            return redirect('meu_tumulo')
    else:
        form = LoginForm() 
    return render(request, 'usuarios/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def home_view(request):
    return render(request, 'usuarios/home.html')


@login_required(login_url='login')
def criar_pedido(request):
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.usuario = request.user 
            pedido.save()
            return redirect('meu_tumulo')
    else:
        form = PedidoForm()
    return render(request, 'usuarios/form_pedido.html', {'form': form, 'acao': 'Novo Pedido Macabro'})


@login_required(login_url='login')
def editar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id, usuario=request.user)
    if request.method == 'POST':
        form = PedidoForm(request.POST, instance=pedido)
        if form.is_valid():
            form.save()
            return redirect('meu_tumulo')
    else:
        form = PedidoForm(instance=pedido)
    return render(request, 'usuarios/form_pedido.html', {'form': form, 'acao': 'Editar Pedido'})

@login_required(login_url='login')
def excluir_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id, usuario=request.user)
    if request.method == 'POST':
        pedido.delete()
        return redirect('meu_tumulo')
    return render(request, 'usuarios/confirmar_exclusao.html', {'pedido': pedido})

def sobre(request):
    pasta_imagens = os.path.join(settings.BASE_DIR, 'static', 'img', 'screenshots')
    
    imagens_carrossel = []
    
    if os.path.exists(pasta_imagens):
        imagens_carrossel = [img for img in os.listdir(pasta_imagens) if img.endswith(('.png', '.jpg', '.jpeg'))]
        
    return render(request, 'usuarios/sobre.html', {'imagens_carrossel': imagens_carrossel})

def contato(request):
    return render(request, 'usuarios/contato.html')

@login_required(login_url='login')
def criar_pedido(request):
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.usuario = request.user
            
            # Tabela de preços fixa no back-end por segurança
            tabela_precos = {
                'padrao': 50.00,
                'deluxe': 80.00,
                'colecionador': 150.00,
                'poster': 30.00,
                'caderno': 40.00
            }
            # Calcula o preço final
            preco_unitario = tabela_precos.get(pedido.edicao, 0.00)
            pedido.preco = preco_unitario * pedido.quantidade
            
            # Força o status inicial
            pedido.status = 'aguardando'
            pedido.save()
            
            # Redireciona para a tela do PIX passando o ID do pedido
            return redirect('pagamento_pix', id=pedido.id)
    else:
        form = PedidoForm()
    return render(request, 'usuarios/form_pedido.html', {'form': form, 'acao': 'Novo Pedido Macabro'})

# --- NOVAS VIEWS (COLE NO FINAL DO ARQUIVO) ---

@login_required(login_url='login')
def pagamento_pix(request, id):
    pedido = get_object_or_404(Pedido, id=id, usuario=request.user)
    return render(request, 'usuarios/aguardando_pagamento.html', {'pedido': pedido})

@login_required(login_url='login')
def meu_tumulo(request):
    # Captura o filtro se o usuário selecionar alguma opção
    filtro_edicao = request.GET.get('filtro_edicao')
    
    # Busca os pedidos do usuário logado (do mais recente para o mais antigo)
    pedidos = Pedido.objects.filter(usuario=request.user).order_by('-data_pedido')
    
    # Aplica o filtro obrigatório do CRUD se solicitado
    if filtro_edicao:
        pedidos = pedidos.filter(edicao=filtro_edicao)
        
    return render(request, 'usuarios/meu_tumulo.html', {
        'pedidos': pedidos, 
        'filtro_edicao': filtro_edicao
    })