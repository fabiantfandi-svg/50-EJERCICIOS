class Tienda:
    def __init__(self):
        self.inventario = {}

    def agregar_producto(self, nombre, cantidad):
        self.inventario[nombre] = cantidad

    def mostrar_inventario(self):
        return self.inventario
