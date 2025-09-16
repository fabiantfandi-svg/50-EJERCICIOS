class AppendTXT:
    def __init__(self, archivo):
        self.archivo = archivo

    def agregar(self, texto):
        with open(self.archivo, "a") as f:
            f.write("\n" + texto)
        print("Texto agregado correctamente.")


a = AppendTXT("ejemplo1.txt")
a.agregar("Este es un nuevo renglón agregado al archivo.")
