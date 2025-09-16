class Inventario:
    def __init__(self):
        self.productos = {} 

    def agregar_producto(self, nombre, cantidad):
        self.productos[nombre] = cantidad

    def mostrar_inventario(self):
        for producto, cantidad in self.productos.items():
            print(f"{producto}: {cantidad} unidades")


tienda = Inventario()
tienda.agregar_producto("Manzanas", 10)
tienda.agregar_producto("Leche", 5)
tienda.mostrar_inventario()
