class Palabra:
    def __init__(self, texto):
        self.texto = texto.lower()

    def contar_vocales(self):
        contador = 0
        for letra in self.texto:
            if letra in "aeiou":
                contador += 1
        return contador


p = Palabra("Programacion")
print("Cantidad de vocales:", p.contar_vocales())
