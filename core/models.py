
from django.db import models


class Cliente(models.Model):
    nome = models.CharField(max_length=120)
    telefone = models.CharField(max_length=20)
    observacoes = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome


class Medida(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="medidas")
    busto = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    cintura = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    quadril = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    comprimento = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    anotacoes = models.TextField(blank=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Medidas de {self.cliente.nome}"


class Pedido(models.Model):
    STATUS_CHOICES = [
        ("orcamento", "Orçamento"),
        ("em_producao", "Em produção"),
        ("prova", "Aguardando prova"),
        ("pronto", "Pronto para entrega"),
        ("entregue", "Entregue"),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="pedidos")
    descricao = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="orcamento")
    valor = models.DecimalField(max_digits=8, decimal_places=2)
    data_entrega = models.DateField()
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.descricao} - {self.cliente.nome}"