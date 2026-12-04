
class Automovil:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
    def mostrar_informacion(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Color:", self.color)
    def arrancar(self):
        print("El automovil", self.marca, self.modelo, "ha arrancado.")
automovil1 = Automovil("Toyota", "Corolla", "Rojo")
automovil2 = Automovil("Chevrolet", "Spark", "Azul")
print("PRIMER AUTOMOVIL")
automovil1.mostrar_informacion()
automovil1.arrancar()
print("SEGUNDO AUTOMOVIL")
automovil2.mostrar_informacion()
automovil2.arrancar()
