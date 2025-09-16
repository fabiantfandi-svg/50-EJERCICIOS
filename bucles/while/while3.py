class Menu:
    def mostrar(self):
        opcion = ""
        while opcion != "3":
            print("\n1. Saludar")
            print("2. Despedirse")
            print("3. Salir")
            opcion = input("Elige una opción: ")

            if opcion == "1":
                print("Hola 👋")
            elif opcion == "2":
                print("Adiós 👋")
        print("Programa terminado")
        

m = Menu()
# m.mostrar()  # interactivo
