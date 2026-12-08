# Sistema de gestión de mascotas

**Estudiante:** Paguay Hidalgo John Henry  
**Asignatura:** Programación Orientada a Objetos  
**Actividad:** Semana 3 - Programación Tradicional y POO en Python

## Descripción de los programas

Los dos programas resuelven el mismo problema: registrar y mostrar el nombre, la especie y la edad de una mascota.

- **Programación Tradicional** (`programacion_tradicional/tradicional.py`): usa variables y funciones para pedir los datos por teclado y mostrarlos.
- **Programación Orientada a Objetos** (`programacion_poo/`): la clase `Mascota` (en `mascota.py`) agrupa los atributos y los métodos `mostrar_informacion()` y `hacer_sonido()`. El archivo `main.py` crea dos objetos y ejecuta sus métodos.



## Reflexión

En la programación tradicional me enfoqué en las acciones: registrar y mostrar. Los datos están separados de las funciones, así que debo pasarlos de una función a otra. Para un programa pequeño es una forma directa y fácil de entender.

En la Programación Orientada a Objetos me enfoqué en el elemento principal del problema, la mascota. La clase reúne sus datos y sus acciones, y con ella puedo crear varios objetos sin repetir la definición. La abstracción se aplica al representar solo lo que el sistema necesita: nombre, especie, edad y sonido.

Considero que la programación tradicional es adecuada para tareas cortas, mientras que la POO es más conveniente cuando el sistema va a crecer, porque permite organizar, reutilizar y mantener mejor el código.
