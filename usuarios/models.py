from django.db import models

class Nota(models.Model):
    nome_aluno = models.CharField(max_length=100)
    disciplina = models.CharField(max_length=100)
    nota_atividades = models.IntegerField()
    nota_trabalho = models.IntegerField()
    nota_prova = models.IntegerField()
    media = models.IntegerField()

    def __str__(self):
        return self.nome_aluno