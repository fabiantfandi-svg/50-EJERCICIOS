class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):   # método con def
        return self.base * self.altura


r = Rectangulo(5, 10)
print("Área del rectángulo:", r.area())
