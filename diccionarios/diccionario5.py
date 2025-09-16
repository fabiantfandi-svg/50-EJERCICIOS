class Contador:
    def __init__(self):
        self.frecuencias = {}  

    def agregar_texto(self, texto):
        palabras = texto.split()
        for palabra in palabras:
            self.frecuencias[palabra] = self.frecuencias.get(palabra, 0) + 1

    def mostrar_frecuencias(self):
        for palabra, veces in self.frecuencias.items():
            print(f"{palabra}: {veces}")


texto = "hola mundo hola python mundo"
contador = Contador()
contador.agregar_texto(texto)
contador.mostrar_frecuencias()
