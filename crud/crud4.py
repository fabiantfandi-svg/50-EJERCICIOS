class ContarLineas:
    def __init__(self, archivo):
        self.archivo = archivo

    def contar(self):
        with open(self.archivo, "r") as f:
            lineas = f.readlines()
        return len(lineas)


c = ContarLineas("ejemplo1.txt")
print("Cantidad de líneas:", c.contar())
