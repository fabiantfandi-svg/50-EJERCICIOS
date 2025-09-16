class Maxim:
    def __init__(self):
        self.numeros = []  

    def agregar_numero(self, numero):
        self.numeros.append(numero)

    def mostrar_mayor(self):
        mayor = self.numeros[0]  
        
        for elemento in self.numeros:
            if elemento > mayor:
                mayor = elemento
        return mayor


num = Maxim()
num.agregar_numero(897)
num.agregar_numero(27)
num.agregar_numero(860)

print(num.mostrar_mayor()) 
