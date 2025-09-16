class Suma:
    def __init__(self):
        self.numeros = []  

    def agregar_numero(self, numero):
        self.numeros.append(numero)

    def mostrar_numeros(self):
        for n in self.numeros:
            print(f"Número: {n}")

    def total(self):
        return sum(self.numeros)


grupo = Suma()
grupo.agregar_numero(10)
grupo.agregar_numero(20)
grupo.agregar_numero(30)

grupo.mostrar_numeros()
print("Suma total:", grupo.total())
