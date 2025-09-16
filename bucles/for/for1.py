class Numeros:
    def __init__(self, lista):
        self.lista = lista

    def mostrar(self):
        for n in self.lista:
            print("Número:", n)


num = Numeros([1, 2, 3, 4, 5])
num.mostrar()
