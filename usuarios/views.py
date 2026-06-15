from urllib import request

from django.shortcuts import render, redirect
from django.http.response import HttpResponse

from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as login_django
from django.contrib import messages 

def login(request):
    if request.method == 'GET':
        return render(request, 'usuarios/login.html')
    if request.method == 'POST':
        email = request.POST['email']
        senha = request.POST['senha']

        user = authenticate(request, username=email, password=senha)
        if user:
            login_django(request, user)
            return render(request, 'usuarios/home.html')

        return render(
            request,
            'usuarios/login.html',
            {'erro': 'E-mail ou senha inválidos!'}
        )

def cadastro(request):
    if request.method == 'GET':
        return render(request, 'usuarios/cadastro.html')

    username = request.POST.get('email')
    email = request.POST.get('email')
    password = request.POST.get('senha')
    first_name = request.POST.get('nome')

    user = User.objects.filter(username=username).first()

    if user:
        return HttpResponse('Usuário já existente!')

    user = User.objects.create_user(
        username=username,
        email=email,
        password=password,
        first_name=first_name
    )

    user.save()

    messages.success(request, 'Usuário cadastrado com sucesso!')

    return redirect('/usuarios/login/')


def lancarNotas(request):
    if request.method == "GET":
        if request.user.is_authenticated:
            return render(request, 'usuarios/lancarNotas.html')
        else:
            return HttpResponse('Faça o login para acessar!')

def home(request):
    return render(request, 'usuarios/home.html')