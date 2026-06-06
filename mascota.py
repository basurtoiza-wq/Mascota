class Mascota:
    def __init__(self, nombre, edad, especie):
        self.nombre = nombre     
        self.edad = edad
        self.especie = especie

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Especie: {self.especie}")

    def hacer_sonido(self):
        if self.especie.lower() == "gato":
            print(f"{self.nombre} está maullando: ¡Miau!")
        elif self.especie.lower() == "perro":
            print(f"{self.nombre} está ladrando: ¡Guau!")
        else:
            print(f"{self.nombre} hace un sonido desconocido.")

    def dormir(self):
        print(f"{self.nombre} está durmiendo.")


gato = Mascota("Simba", 2, "Gato")
perro = Mascota("Gus", 4, "Perro")

print(" PERRO ")
perro.mostrar_informacion()
perro.hacer_sonido()
perro.dormir()

print(" GATO ")
gato.mostrar_informacion()
gato.hacer_sonido()
gato.dormir()


