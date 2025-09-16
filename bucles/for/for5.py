class Diccionario:
    def __init__(self, datos):
        self.datos = datos

    def mostrar(self):
        for clave, valor in self.datos.items():
            print(f"{clave}: {valor}")


d = Diccionario({"nombre": "Ana", "edad": 20, "ciudad": "Bogotá"})
d.mostrar()
