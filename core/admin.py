from django.contrib import admin
from .models import Cliente, Medida, Pedido

admin.site.register(Cliente)
admin.site.register(Medida)
admin.site.register(Pedido)
