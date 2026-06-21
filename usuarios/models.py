from django.db import models
from django.contrib.auth.models import User  # <--- ESSA É A LINHA QUE FALTAVA

class Pedido(models.Model):
    EDICOES = (
        ('padrao', 'Edição Padrão (Jogo Base)'),
        ('deluxe', 'Edição Deluxe (Jogo + Trilha Sonora)'),
        ('colecionador', 'Edição Quase Morto (Física + Brindes)'),
    )
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    edicao = models.CharField(max_length=20, choices=EDICOES)
    quantidade = models.IntegerField(default=1)
    data_pedido = models.DateTimeField(auto_now_add=True)
    observacoes = models.TextField(blank=True, null=True, help_text="Alguma observação macabra?")

    def __str__(self):
        return f"Pedido #{self.id} - {self.usuario.username} - {self.get_edicao_display()}"

class Nota(models.Model):
    nome_aluno = models.CharField(max_length=100)
    disciplina = models.CharField(max_length=100)
    nota_atividades = models.IntegerField()
    nota_trabalho = models.IntegerField()
    nota_prova = models.IntegerField()
    media = models.IntegerField()

    def __str__(self):
        return self.nome_aluno


class Selecao(models.Model):
    nome_selecao = models.CharField(max_length=100)
    confederacao = models.CharField(max_length=100)
    motivo_nao_ida = models.CharField(max_length=200)

    def __str__(self):
        return self.nome_selecao
    
class Pedido(models.Model):
    EDICOES = (
        ('padrao', 'Edição Padrão (Jogo Base) - Digital'),
        ('deluxe', 'Edição Deluxe (Jogo + Trilha) - Digital'),
        ('colecionador', 'Edição Quase Morto (Física + Brindes)'),
        ('poster', 'Poster Exclusivo A3 (Físico)'),
        ('caderno', 'Caderno de Anotações Macabro (Físico)'),
    )
    
    STATUS_CHOICES = (
        ('aguardando', 'Aguardando Pagamento'),
        ('pago', 'Pagamento Confirmado'),
        ('enviado', 'Enviado pelo Além'),
        ('entregue', 'Entregue aos Vivos'),
    )

    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    edicao = models.CharField(max_length=20, choices=EDICOES)
    quantidade = models.IntegerField(default=1)
    
    # Novos campos para o e-commerce refinado
    preco = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='aguardando')
    endereco = models.TextField(blank=True, null=True, help_text="Obrigatório apenas para itens físicos.")
    
    data_pedido = models.DateTimeField(auto_now_add=True)
    observacoes = models.TextField(blank=True, null=True, help_text="Alguma observação macabra?")

    def __str__(self):
        return f"Pedido #{self.id} - {self.usuario.username} - {self.get_status_display()}"    