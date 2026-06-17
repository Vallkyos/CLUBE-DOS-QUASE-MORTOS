from django.shortcuts import render, redirect, get_object_or_404
from django.http.response import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as login_django
from django.contrib import messages

from .models import Selecao

def login(request):
    if request.method == 'GET':
        return render(request, 'usuarios/login.html')
    if request.method == 'POST':
        email = request.POST['email']
        senha = request.POST['senha']

        user = authenticate(request, username=email, password=senha)
        if user:
            login_django(request, user)
            return redirect('home') 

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
    return render(request, 'usuarios/lancarNotas.html')

def home(request):
    return render(request, 'usuarios/home.html')

def lancarSelecao(request):
    if request.method == 'POST':
        nome_selecao = request.POST.get('nome_selecao')
        confederacao = request.POST.get('confederacao')
        motivo_nao_ida = request.POST.get('motivo_nao_ida')

        selecao = Selecao(
            nome_selecao=nome_selecao,
            confederacao=confederacao,
            motivo_nao_ida=motivo_nao_ida
        )
        selecao.save()

        messages.success(request, 'Seleção registrada com sucesso!')
        return redirect('/usuarios/lancarNotas/') 

    return render(request, 'usuarios/lancarNotas.html')

def selecoes(request):
    selecoes_sofa = Selecao.objects.all()

    return render(
        request,
        'usuarios/selecoes.html',
        {'selecoes_sofa': selecoes_sofa}
    )

def excluirSelecao(request, id):
    selecao = get_object_or_404(Selecao, id=id)
    selecao.delete()
    
    messages.success(request, 'Seleção removida com sucesso!')
    return redirect('/usuarios/selecoes/#sofa')

def excluirSelecionadas(request):
    if request.method == 'POST':
        ids = request.POST.getlist('selecoes')

        if ids:
            Selecao.objects.filter(id__in=ids).delete()
    return redirect('/usuarios/selecoes/#sofa')


# --- Views das páginas individuais das seleções ---

def brasil(request):
    return render(request, 'usuarios/brasil.html')

def argentina(request):
    return render(request, 'usuarios/argentina.html')

def franca(request):
    return render(request, 'usuarios/franca.html')

def espanha(request):
    return render(request, 'usuarios/espanha.html')

def alemanha(request):
    return render(request, 'usuarios/alemanha.html')

def portugal(request):
    return render(request, 'usuarios/portugal.html')

def inglaterra(request):
    return render(request, 'usuarios/inglaterra.html')

def mexico(request):
    return render(request, 'usuarios/mexico.html')

def eua(request):
    return render(request, 'usuarios/eua.html')

def canada(request):
    return render(request, 'usuarios/canada.html')

def japao(request):
    return render(request, 'usuarios/japao.html')

def holanda(request):
    return render(request, 'usuarios/holanda.html')