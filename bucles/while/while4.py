class Acumulador:
    def __init__(self, tope):
        self.tope = tope

    def acumular(self):
        total = 0
        while total < self.tope:
            num = int(input("Ingresa un número: "))
            total += num
            print("Total acumulado:", total)
        print("Se alcanzó el tope:", self.tope)


a = Acumulador(20)
# a.acumular()
