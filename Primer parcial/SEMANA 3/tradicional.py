# ==========================================
# Programación Tradicional
# Sistema básico de Mascotas
# ==========================================

# Función para pedir los datos por teclado
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = input("Ingrese la edad: ")

    return nombre, especie, edad


# Función para mostrar los datos registrados
def mostrar_mascota(nombre, especie, edad):
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad}")


# Programa principal

nombre, especie, edad = registrar_mascota()

mostrar_mascota(nombre, especie, edad)
