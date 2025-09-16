class Estudiante:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def aprobar(self):
        if self.nota >= 3.0:
            return f"{self.nombre} aprobó con nota {self.nota}"
        else:
            return f"{self.nombre} reprobó con nota {self.nota}"


e = Estudiante("Juan", 2.8)
print(e.aprobar())
