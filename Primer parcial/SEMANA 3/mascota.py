# ==========================================
# Clase Mascota
# ==========================================

# Abstracción: solo se representan los datos y acciones
# de una mascota que el sistema necesita

class Mascota:

    # Constructor: asigna los atributos del objeto
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar los datos
    def mostrar_informacion(self):
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} años")

    # Método para hacer un sonido según la especie
    def hacer_sonido(self):
        if self.especie == "Perro":
            print(f"{self.nombre} dice: ¡Guau!")
        elif self.especie == "Gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido.")
