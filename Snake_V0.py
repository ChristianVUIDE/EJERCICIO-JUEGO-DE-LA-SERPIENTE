#Importar la librería random de python para generar la comida en espacios aleatorios dentro del escenario
import random

# Definir el escenario del juego de la serpiente
ANCHO = 10
ALTO = 10
# Definir la ubicación inicial de la serpiente, la dirección inicial del movimiento y el puntaje de partida
serpiente = [(5, 5), (5, 4), (5, 3)]
direccion = (0, 1)
puntaje = 0

# Función para crear la comida en una posición aleatoria
def crear_comida(posición_actual):
	espacios_libres = []
	for fila in range(ALTO):
		for columna in range(ANCHO):
			#verifica en cada movimiento la posición actual de la serpiente
			celda = (fila, columna)
			posicion_ocupada = False
			for parte_serpiente in serpiente:
				if parte_serpiente == celda or celda == posicion_actual:
					posicion_ocupada = True
			# si existen posiciones que no esten ocupadas se agragan a la lista de espacios libres para colocar la comida
			if posicion_ocupada == False:
				espacios_libres.append(celda)
    
    # revisar si existen espacios libres para colocar la comida, si no hay espacios libres se retorna None
	if len(espacios_libres) == 0:
		return None
    #si existen espacios vacíos debe seleccionar aleatoriamente para crear comida dentro de rango alto y ancho
	return random.choice(espacios_libres)

# Función para dibujar el escenario con la serpiente, comida y límites
def dibujar_tablero(comida):
	print("+" + ("-" * ANCHO )+ "+")
    
	for fila in range(ALTO):
		linea = "|"
        # Después de la primera columna se verifica la posición inicial de la serpiente y se coloca la representación gráfica de la cabeza, cuerpo y la comida
		for columna in range(ANCHO):
			posicion = (fila, columna)
        
			if posicion == serpiente[0]:
				linea += "D"
			elif posicion in serpiente:
				linea += "O"
			elif posicion == comida:
				linea += "C"
			else:
				linea += " "
		#En la última columna se coloca la línea vertical para limitar el escenario
		print(linea + "|")
	# Representar la última fila del escenario
	print("+" + ("-" * ANCHO) + "+")

# Dar indicaciones al jugador para mover y salir del juego
posicion_actual = serpiente[0]
comida = crear_comida(posicion_actual)

print("Juego de la serpiente - usa W/A/S/D para moverte y Q para salir")
# Condición de funcionamiento del juego 
while True:
	dibujar_tablero(comida)
	print("Puntaje:", puntaje)
	#Solicitar el ingreo de las letras para mover a la serpiente y en caso de colocar mayúsculas, cambiar automáticamente a minúsculas
	tecla = input("Movimiento: ").lower()
	#el primer condicional permite salir del juego interrumpiendo cualquier otra selección de movimiento la cual es interrumpida por el break
	if tecla == "q":
		print("Saliste del juego.")
		break
	elif tecla == "w":
		nueva_direccion = (-1, 0)
	elif tecla == "s":
		nueva_direccion = (1, 0)
	elif tecla == "a":
		nueva_direccion = (0, -1)
	elif tecla == "d":
		nueva_direccion = (0, 1)
	#en caso de pulsar teclas no válidas debe salir un mensaje de error y continuar con el juego
	else:
		print("Tecla no valida. Usa W, A, S, D o Q.")
		continue
#Esta condicional se coloca para evitar que la serpiente realice movimientos de 180 grados de cambio de dirección, continua en la dirección anterior.
	if nueva_direccion == (-direccion[0], -direccion[1]):
		print("No puedes realizar giros mayores a 90 grados.")
	else:
		direccion = nueva_direccion
	
 # Se calcula la nueva posición de la cabeza de la serpiente sumando la dirección en X y Y
	nueva_cabeza = (
		serpiente[0][0] + direccion[0],
		serpiente[0][1] + direccion[1],
	)
# Aprovechando el movimiento de la cabeza de la serpiente, verificamos la colisión con las paredes superior, inferior y laterales
	if (
		nueva_cabeza[0] < 0
		or nueva_cabeza[0] >= ALTO
		or nueva_cabeza[1] < 0
		or nueva_cabeza[1] >= ANCHO
	):
		print("Perdiste: chocaste contra la pared.")
		break
# Aprovechando el movimiento de la cabeza de la serpiente, verificamos si la colisión se realizó con el cuerpo de la serpiente
	if nueva_cabeza in serpiente[:-1]:
		print("Perdiste: chocaste contra el cuerpo de la serpiente.")
		break

	serpiente.insert(0, nueva_cabeza)
# Si la nueva posición de la cabeza coincide con la posición de la comida, incrementa el puntaje y genera una nueva comida; eliminar el ultimo tramo de la cola en caso de no haber comido
	if nueva_cabeza == comida:
		puntaje += 1
		comida = crear_comida(posicion_actual)
		# si no hay espacios libres para colocar comida, se ha ganado el juego
		if comida is None:
			dibujar_tablero(comida)
			print("Ganaste: llenaste todo el tablero.")
			break
	else: 
		nueva_serpiente = []
		for i in range(len(serpiente) - 1):
			nueva_serpiente.append(serpiente[i])
		serpiente = nueva_serpiente