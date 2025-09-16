class Agenda:
    def __init__(self):
        self.contactos = {}  

    def agregar_contacto(self, nombre, telefono):
        self.contactos[nombre] = telefono

    def mostrar_contactos(self):
        for nombre, telefono in self.contactos.items():
            print(f"{nombre}: {telefono}")


agenda = Agenda()
agenda.agregar_contacto("Carlos", "321456789")
agenda.agregar_contacto("Ana", "310987654")
agenda.mostrar_contactos()
