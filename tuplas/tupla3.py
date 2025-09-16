class Concatenar:
    def __init__(self, tupla1, tupla2):
        self.tupla1 = tupla1
        self.tupla2 = tupla2

    def unir(self):
        return self.tupla1 + self.tupla2


a = (1, 2, 3)
b = (4, 5, 6)
union = Concatenar(a, b)
print("Tuplas unidas:", union.unir())
