class Busqueda:
    def __init__(self, tupla):
        self.tupla = tupla

    def existe(self, valor):
        return valor in self.tupla


colores = ("rojo", "verde", "azul", "amarillo")
buscador = Busqueda(colores)
print("¿Está 'verde'?", buscador.existe("verde"))
print("¿Está 'morado'?", buscador.existe("morado"))
