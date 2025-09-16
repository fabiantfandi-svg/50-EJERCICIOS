class LectorTXT:
    def __init__(self, archivo):
        self.archivo = archivo

    def leer(self):
        with open(self.archivo, "r") as f:
            contenido = f.read()
        return contenido


l = LectorTXT("ejemplo1.txt")
print("Contenido del archivo:\n", l.leer())
