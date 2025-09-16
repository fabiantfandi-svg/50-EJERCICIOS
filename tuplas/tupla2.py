class Notas:
    def __init__(self, calificaciones):
        self.calificaciones = calificaciones  

    def promedio(self):
        return sum(self.calificaciones) / len(self.calificaciones)


tupla_notas = (4.0, 3.5, 5.0, 4.5)
alumno = Notas(tupla_notas)
print("Promedio del alumno:", alumno.promedio())
