class Mascota:
    def __init__(self, nombre, edad, tipo):
        self.nombre = nombre
        self.edad = edad
        self.tipo = tipo

    def saludar(self):
        print("Hola, soy", self.nombre)

    def info(self):
        print("Tengo", self.edad, "años y soy un", self.tipo)


mascota1 = Mascota("Luna", 2, "perro")
mascota2 = Mascota("Milo", 3, "gato")

mascota1.saludar()
mascota1.info()

mascota2.saludar()
mascota2.info()