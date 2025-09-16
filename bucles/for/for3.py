class Palabra:
    def __init__(self, texto):
        self.texto = texto

    def mostrar_letras(self):
        for letra in self.texto:
            print(letra)


p = Palabra("Python")
p.mostrar_letras()
