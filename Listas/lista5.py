class Tareas:
    def __init__(self):
        self.tareas = [] 

    def agregar_tarea(self, descripcion):
        self.tareas.append({"descripcion": descripcion, "completada": False})

    def mostrar_tareas(self):
        for i, tarea in enumerate(self.tareas, start=1):
            estado = "✅ Completada" if tarea["completada"] else "❌ Pendiente"
            print(f"{i}. {tarea['descripcion']} - {estado}")

    def completar_tarea(self, numero):
        if 0 < numero <= len(self.tareas):
            self.tareas[numero-1]["completada"] = True
        else:
            print("Número de tarea inválido.")


pendientes = Tareas()
pendientes.agregar_tarea("Estudiar Python")
pendientes.agregar_tarea("Hacer ejercicio")
pendientes.agregar_tarea("Leer un libro")

pendientes.mostrar_tareas()
pendientes.completar_tarea(2) 
print("\nDespués de completar una tarea:\n")
pendientes.mostrar_tareas()
