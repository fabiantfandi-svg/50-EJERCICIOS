class Suma:
    def __init__(self, lista):
        self.lista = lista

    def total(self):
        suma = 0
        for n in self.lista:
            suma += n
        return suma


s = Suma([5, 10, 15, 20])
print("Suma total:", s.total())
