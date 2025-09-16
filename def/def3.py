class Temperatura:
    def __init__(self, celsius):
        self.celsius = celsius

    def a_fahrenheit(self):   # método con def
        return (self.celsius * 9/5) + 32


t = Temperatura(25)
print("25°C en Fahrenheit:", t.a_fahrenheit())

