class EscritorTXT:
    def __init__(self, archivo):
        self.archivo = archivo

    def escribir(self, texto):
        with open(self.archivo, "w") as f:
            f.write(texto)
        print("Texto escrito correctamente.")


e = EscritorTXT("ejemplo1.txt")
e.escribir("Hola, este es el primer texto en el archivo.")
