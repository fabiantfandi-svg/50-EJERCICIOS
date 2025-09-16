class Cuadrados:
    def __init__(self, numeros):
        self.numeros = numeros

    def calcular(self):
        for n in self.numeros:
            print(f"{n} ^ 2 = {n**2}")


c = Cuadrados([2, 4, 6])
c.calcular()
