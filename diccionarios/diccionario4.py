class Traductor:
    def __init__(self):
        self.diccionario = {}  
    def agregar_palabra(self, esp, ing):
        self.diccionario[esp] = ing

    def traducir(self, palabra):
        return self.diccionario.get(palabra, "No encontrada")


trad = Traductor()
trad.agregar_palabra("gato", "cat")
trad.agregar_palabra("perro", "dog")

print("Traducción de 'gato':", trad.traducir("gato"))
print("Traducción de 'casa':", trad.traducir("casa"))
