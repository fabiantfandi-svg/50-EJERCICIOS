class Filtrar:
    def __init__(self, tupla):
        self.tupla = tupla

    def pares(self):
        return tuple(x for x in self.tupla if x % 2 == 0)


numeros = (1, 2, 3, 4, 5, 6)
filtro = Filtrar(numeros)
print("Números pares:", filtro.pares())
