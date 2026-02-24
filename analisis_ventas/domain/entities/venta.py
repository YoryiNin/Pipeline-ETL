from datetime import date

class Venta:
    def __init__(self, venta_id, cliente_id, fecha: date, estado, total=0.0):
        self.venta_id = venta_id
        self.cliente_id = cliente_id
        self.fecha = fecha
        self.estado = estado
        self.total = total

    def actualizar_total(self, nuevo_total):
        self.total = nuevo_total

    def esta_pagada(self):
        return self.estado.lower() == "pagado"