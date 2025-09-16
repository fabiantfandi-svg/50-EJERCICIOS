class Numero:
    def __init__(self, valor):
        self.valor = valor

    def verificar(self):
        if self.valor > 0:
            return "El número es positivo"
        elif self.valor < 0:
            return "El número es negativo"
        else:
            return "El número es cero"


n = Numero(-5)
print(n.verificar())
