class Acceso:
    def __init__(self, password):
        self.password = password

    def verificar(self, intento):
        if intento == self.password:
            return "Acceso concedido"
        else:
            return "Acceso denegado"


usuario = Acceso("1234")
print(usuario.verificar("1234"))
print(usuario.verificar("abcd"))

