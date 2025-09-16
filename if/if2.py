class Persona:
    def __init__(self, edad):
        self.edad = edad

    def clasificar(self):
        if self.edad < 12:
            return "Niño"
        elif self.edad < 18:
            return "Adolescente"
        elif self.edad < 60:
            return "Adulto"
        else:
            return "Adulto mayor"


p = Persona(25)
print("Clasificación:", p.clasificar())
