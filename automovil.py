class Automovil:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color

    def mostrar_datos(self):
        print(f"{self.marca} {self.modelo}, color {self.color}")

    def encender(self):
        print(f"El {self.marca} {self.modelo} ha encendido.")


auto1 = Automovil("Kia", "Soluto", "blanco")
auto2 = Automovil("Toyota", "Corolla", "gris")

auto1.mostrar_datos()
auto1.encender()

auto2.mostrar_datos()
auto2.encender()