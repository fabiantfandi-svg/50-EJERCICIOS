class Vehiculo:
    def __init__(self, marca):
        self.marca = marca
        self.velocidad = 0

    def acelerar(self, cantidad):
        self.velocidad += cantidad

    def frenar(self, cantidad):
        self.velocidad = max(0, self.velocidad - cantidad)
