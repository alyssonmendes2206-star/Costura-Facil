from django.contrib import admin
from .models import Cliente, Medida, Pedido

admin.site.site_header = "CosturaFácil — Painel do Ateliê"
admin.site.site_title = "CosturaFácil"
admin.site.index_title = "Gestão de Clientes, Medidas e Pedidos"


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nome", "telefone", "criado_em")
    search_fields = ("nome", "telefone")
    ordering = ("nome",)


@admin.register(Medida)
class MedidaAdmin(admin.ModelAdmin):
    list_display = ("cliente", "busto", "cintura", "quadril", "comprimento", "atualizado_em")
    search_fields = ("cliente__nome",)


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("descricao", "cliente", "status", "valor", "data_entrega")
    list_filter = ("status", "data_entrega")
    search_fields = ("descricao", "cliente__nome")
    list_editable = ("status",)
    ordering = ("data_entrega",)