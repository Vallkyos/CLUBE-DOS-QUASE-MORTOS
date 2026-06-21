from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Pedido

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['edicao', 'quantidade', 'observacoes']
        widgets = {
            'edicao': forms.Select(attrs={'class': 'form-select bg-dark text-light border-danger'}),
            'quantidade': forms.NumberInput(attrs={'class': 'form-control bg-dark text-light border-danger', 'min': 1}),
            'observacoes': forms.Textarea(attrs={'class': 'form-control bg-dark text-light border-danger', 'rows': 3}),
        }

class CadastroForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username']
        labels = {'username': 'E-mail'} 

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control bg-dark text-light border-danger'

class LoginForm(AuthenticationForm):
    def __init__(self, request=None, *args, **kwargs):
        super().__init__(request, *args, **kwargs)
        
        self.fields['username'].label = "E-mail"
        # Pinta os campos de usuário e senha de preto com borda vermelha
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control bg-dark text-light border-danger'

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        # Adicionamos o 'endereco' aqui:
        fields = ['edicao', 'quantidade', 'endereco', 'observacoes']
        
        widgets = {
            'edicao': forms.Select(attrs={'class': 'form-select bg-dark text-light border-danger', 'id': 'select-edicao'}),
            'quantidade': forms.NumberInput(attrs={'class': 'form-control bg-dark text-light border-danger', 'min': 1, 'id': 'input-quantidade'}),
            # Novo campo de endereço:
            'endereco': forms.Textarea(attrs={'class': 'form-control bg-dark text-light border-danger', 'rows': 2, 'id': 'input-endereco', 'placeholder': 'Rua dos Sustos, 666 - Bairro Sombrio. (Apenas se comprou itens físicos)'}),
            'observacoes': forms.Textarea(attrs={'class': 'form-control bg-dark text-light border-danger', 'rows': 2}),
        }