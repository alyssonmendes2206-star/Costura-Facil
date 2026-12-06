from django.shortcuts import render
from .models import Pedido


def lista_pedidos(request):
    pedidos = Pedido.objects.select_related("cliente").order_by("data_entrega")
    return render(request, "core/lista_pedidos.html", {"pedidos": pedidos})