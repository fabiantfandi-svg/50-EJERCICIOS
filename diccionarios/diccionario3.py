class Notas:
    def __init__(self):
        self.alumnos = {}  

    def agregar_alumno(self, nombre, nota):
        self.alumnos[nombre] = nota

    def mostrar_notas(self):
        for alumno, nota in self.alumnos.items():
            print(f"{alumno}: {nota}")


grupo = Notas()
grupo.agregar_alumno("Juan", 4.5)
grupo.agregar_alumno("María", 3.8)
grupo.mostrar_notas()
