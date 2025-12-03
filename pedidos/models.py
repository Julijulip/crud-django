from django.db import models

ESTADOS = (
    ('Pendiente', 'Pendiente'),
    ('Enviado', 'Enviado'),
    ('Entregado', 'Entregado'),
)

class Pedido(models.Model):
    cliente = models.CharField(max_length=100)
    producto = models.CharField(max_length=100)
    cantidad = models.IntegerField()
    fecha = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Pendiente')

    def __str__(self):
        return f"{self.cliente} - {self.producto}"
