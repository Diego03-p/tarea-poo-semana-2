class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def presentarse(self):
        print(f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}.")

    def cambiar_carrera(self, nueva_carrera):
        self.carrera = nueva_carrera
        print(f"{self.nombre} ahora estudia {self.carrera}.")


estudiante1 = Estudiante("Ana", 20, "Ingeniería en Sistemas")
estudiante2 = Estudiante("Carlos", 22, "Contabilidad")

estudiante1.presentarse()
estudiante2.presentarse()

print("\nCambio de carrera:")
estudiante1.cambiar_carrera("Desarrollo de Software")
estudiante1.presentarse()
