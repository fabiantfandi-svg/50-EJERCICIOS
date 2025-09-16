class Operaciones:
    def __init__(self, numeros):
        self.numeros = numeros  

    def sumar(self):
        return sum(self.numeros)


tupla = (10, 20, 30, 40)
op = Operaciones(tupla)
print("Suma de la tupla:", op.sumar())
