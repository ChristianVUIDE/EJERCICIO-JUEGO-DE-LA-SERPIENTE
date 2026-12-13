# EJERCICIO-JUEGO-DE-LA-SERPIENTE
## TRABAJO AUTÓNOMO DE LÓGICA DE PROGRAMACIÓN

### - Nombre del proyecto: Software juego de la serpiente
  
### - Elaborado por: Christian Vaca

### - Introducción:
Este proyecto integrador abarca el desarrollo del software juego de la serpiente en el lenguaje de programación Python y ejecutado directamente en el terminal de VSCode.

### - Descripción del problema:
Identificar el problema algorítmico para el desarrollo del juego de la serpiente en VSCode con la extensión de Python y establecer los pasos fundamentales para codificar un software funcional del juego de la serpiente con el lenguaje de programación Python.

### - Objetivo del sistema: Recrear el juego de la serpiente en el entorno de desarrollo VSCode como parte del aprendizaje de la lógica de la programación y la aplicación en el desarrollo del software.

### - Relación con los contenidos de la asignatura
El software del juego de la serpiente integra los conocimientos adquiridos durante el curso de lógica de Programación de la UIDE, el cual inicia con la identificación del problema y tipo de problema a resolver, de igual forma la aplicación de los pasos para resolución de problemas mediante el desarrollo de potenciales reapuestas al problema y selección de la mejor respuesta al problema, este procedimiento es cíclico ya que se puede seleccionar varias alternativas conforme se mejore la comprensión del problema. 
Una vez comprendido el problema, se desarrollan los diagramas de uso del software y de arquitectura con la finalidad de establecer un pseudocódigo a través del uso de algoritmos y una imagen para mejorar la comprensión de la solución seleccionada y establecer las funcionalidades fundamentales del software a desarrollar.
Partiendo del conocimiento. Se aplica el ciclo de desarrollo de algoritmos desde el entendimiento, planificación, diseño, codificación y pruebas previos a la elaboración de la documentación.
Durante el desarrollo del juego de la serpiente se aplicaron los conocimientos del uso de operadores lógicos y racionales dentro del lenguaje de programación Python; de igual forma, el uso de condicionales como son "if", "elif" y "else" para establecer condiciones tanto en la ubicación de la serpiente como en la generación de los alimentos. El uso de bucles mediante el uso de "While" y "for" como parte principal del juego de la serpiente se realiza para mantener activo el juego hasta cumplir las condiciones de victoria o derrota, la derrota se identifica mediante el uso de condicionales para la identificación de colisiones con los bordes del escenario o al chocar la cabeza de la serpiente con su propio cuerpo.
  
### - Descripción de las funcionalidades:
1. Visualización del escenario: para el desarrollo del juego de la serpiente en un tablero de 10x10, en el terminal de VSCode.
2. Control y movimiento: Solicitar al usuario o jugador las teclas de entrada permitidas, como son: w, a, s, d y q, siendo las cuatro primeras letras enfocadas al movimiento y la letra "q" para salir del software. Como parte del control y movimiento, se han colocado prohibiciones de movimientos mayores a 90°, evitando que exista una superposición de la serpiente con su propio cuerpo. El movimiento se realiza por turnos, así que el usuario puede realizar los movimientos en el terminal de VSCode cada vez que se le solicite.
3. Alimentos aleatorios: Se generan alimentos aleatorios en los espacios vacíos dentro del escenario establecido de 10x10 mediante la inclusión y verificación en cada turno de los espacios disponibles y la presencia de un alimento en el escenario. Una vez que la serpiente ha alcanzado un alimento, se genera automáticamente el siguiente mientras existan espacios vacíos donde pueda generarse.
4. Detección de colisiones: una vez que se inicia el movimiento, se verifican las coordenadas de ubicación de la cabeza de la serpiente en relación a los bordes superiores y laterales del escenario; en caso de sobrepasar, se dará por terminado el juego. De igual forma, se consideran colisiones entre la cabeza de la serpiente y la ubicación de los distintos segmentos de la serpiente; al existir estas colisiones, se termina el juego.
5. Puntaje: se suma 1 cada vez que la serpiente alcanza un alimento.
6. Reinicio: el usuario o jugador tiene la habilidad de salir del juego ingresando la letra "q" en cualquier momento de la partida para reiniciar nuevamente el software.

### - Impacto tecnológico en la sociedad:
El impacto del juego de la serpiente con Python en VSCode con la sociedad es exponer a la sociedad a las aplicaciones elementales de los lenguajes de programación, la estructura de un software, en este caso un juego, y como definir las funcionalidades principales mediante el uso de diagramas de uso y arquitectura, funciona como un proyecto educativo el cual enseña los componentes básicos del lenguaje de programación en Python, su estructura, sintaxis y semantica al momento de escribir el código y los comentarios en cada parte del desarrollo para mejorar la comprención de cada parte del código.

### - Fecha_ 13 de diciembre de 2026
