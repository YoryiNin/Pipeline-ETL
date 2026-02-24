class DetalleVenta:
    def __init__(self, venta_id, product_id, cantidad, subtotal):
        self.venta_id = venta_id
        self.product_id = product_id
        self.cantidad = cantidad
        self.subtotal = subtotal

    def calcular_subtotal(self, precio_unitario):
        self.subtotal = self.cantidad * precio_unitario