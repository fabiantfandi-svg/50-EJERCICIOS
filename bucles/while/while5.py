class CuentaAtras:
    def __init__(self, inicio):
        self.inicio = inicio

    def iniciar(self):
        n = self.inicio
        while n > 0:
            print(n)
            n -= 1
        print("¡Tiempo terminado!")


c = CuentaAtras(5)
c.iniciar()
