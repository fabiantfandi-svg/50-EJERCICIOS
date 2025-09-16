class Calculadora:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def sumar(self):
        return self.a + self.b

    def restar(self):
        return self.a - self.b


calc = Calculadora(8, 3)
print("Suma:", calc.sumar())
print("Resta:", calc.restar())
