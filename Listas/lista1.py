class Alumnos:
    def __init__(self):
        self.alumnos = []  

    def agregar_alumno(self, nombre, apellido, edad):
        self.alumnos.append((nombre, apellido, edad))

    def mostrar_alumnos(self):
        for nombre, apellido, edad in self.alumnos:
            print(f"Bienvenido {nombre} {apellido} con edad de {edad}")
grupo = Alumnos()
grupo.agregar_alumno("Juan","Cortes","70")
grupo.agregar_alumno("Samuel","Zamora","24")
grupo.agregar_alumno("Felipe","Ariaz","5")

grupo.mostrar_alumnos