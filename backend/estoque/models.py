from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.

class Produto(models.Model):
    STATUS_CHOICES = [
        ('INDISPONIVEL', 'Indisponivel'),
        ('DISPONIVEL', 'Disponivel'),
    ]
    nome = models.CharField(max_length=200, verbose_name="Nome Produto")
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='DISPONIVEL')
    qtd_estoque = models.IntegerField(max_length=50, unique=True, verbose_name="Quantidade em estoque")

    def __str__(self):
        return self.nome