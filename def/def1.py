class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def saludar(self):   # método con def
        return f"Hola, mi nombre es {self.nombre}"


p = Persona("Juan")
print(p.saludar())
