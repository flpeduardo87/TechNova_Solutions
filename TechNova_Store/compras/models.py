from django.db import models

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade_estoque = models.IntegerField()
    imagem = models.CharField(max_length=200, blank=True, default='📦')
    
    def __str__(self):
        return self.nome