class Inventario:
    def __init__(self):
        self.productos = []  

    def agregar_producto(self, nombre, cantidad, precio):
        self.productos.append((nombre, cantidad, precio))

    def mostrar_inventario(self):
        for nombre, cantidad, precio in self.productos:
            print(f"Producto: {nombre}, Cantidad: {cantidad}, Precio: ${precio}")

    def valor_total(self):
        total = 0
        for _, cantidad, precio in self.productos:
            total += cantidad * precio
        return total


# Uso
tienda = Inventario()
tienda.agregar_producto("Manzanas", 10, 2.5)
tienda.agregar_producto("Leche", 5, 3.0)
tienda.agregar_producto("Pan", 8, 1.2)

tienda.mostrar_inventario()
print("Valor total del inventario: $", tienda.valor_total())
