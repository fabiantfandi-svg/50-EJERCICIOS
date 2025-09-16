class Buscador:
    def __init__(self, archivo):
        self.archivo = archivo

    def buscar(self, palabra):
        with open(self.archivo, "r") as f:
            for num, linea in enumerate(f, start=1):
                if palabra in linea:
                    print(f"Encontrado en línea {num}: {linea.strip()}")


b = Buscador("ejemplo1.txt")
b.buscar("nuevo")
