class Palabra:
    def __init__(self, texto):
        self.texto = texto

    def evaluar(self):
        if len(self.texto) <= 5:
            return "La palabra es corta"
        else:
            return "La palabra es larga"


w = Palabra("python")
print(w.evaluar())
