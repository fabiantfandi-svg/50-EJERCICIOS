class Agenda:
    def __init__(self):
        self.contactos = {}

    def agregar_contacto(self, nombre, telefono):
        self.contactos[nombre] = telefono

    def buscar_contacto(self, nombre):
        return self.contactos.get(nombre, "No encontrado")
