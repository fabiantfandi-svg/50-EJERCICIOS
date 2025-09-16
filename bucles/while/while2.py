class Juego:
    def __init__(self, secreto):
        self.secreto = secreto

    def adivinar(self):
        intento = 0
        while intento != self.secreto:
            intento = int(input("Adivina el número: "))
            if intento < self.secreto:
                print("Muy bajo")
            elif intento > self.secreto:
                print("Muy alto")
        print("¡Correcto!")


j = Juego(7)
# j.adivinar()  # activa el juego
