class Temporizador:
    def __init__(self, tiempo):
        self.tiempo = tiempo

    def cuenta_regresiva(self):
        while self.tiempo > 0:
            print(self.tiempo)
            self.tiempo -= 1
        print("¡Tiempo terminado!")
