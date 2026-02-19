class JuegoFantasma:
    def __init__(self): # agregue el constructor para q sea siempre de inicio esa vida y monedas
        self.vida = 10
        self.monedas = 20

    def menu_juego(self, opciones): # funcion logicaa como la tuya pero en menu mas recortado
        if opciones == 1:
            self.vida -= 1
            self.monedas += 2 
            print("¡Peleaste! Perdiste 1 de vida pero ganaste 2 monedas.")
        elif opciones == 2:
            self.monedas -= 1 
            print("Esquivaste, pero se te cayó 1 moneda en la carrera.")
        elif opciones == 3:
            self.vida -= 3 
            print("Te quedaste mirando y el enemigo te dio un buen golpe. Perdiste 3 de vida.")
        

        print(f"--- Estado actual: Vida {self.vida} | Monedas {self.monedas} ---")

# la ejecucion 
print("EL JUEGO DE LA CASA EMBRUJADA")
nombre = input("Ingrese su nombre: ")

# variable para llamar la clase de arriba 
partida = JuegoFantasma()

print(f"\nBienvenido {nombre} a la primera sala.")
print("Entras con cautela y de repente aparece un fantasma malévolo")
print("""
     .-.
    (o o)  Boo!
    | O
    |   /
    '---'
    """)
decision = int(input("¿Qué haces? -- Pelear (1) -- Esquivar (2) -- Observar (3): ")) 
partida.menu_juego(decision) # esto equivale a JuegoFantasma.menu_juego, toma un solo atributo q es "opciones"


if partida.vida > 0: 
    print("\nAvanzas a la siguiente sala...")
    print("Aparece un murciélago gigante colgado del techo")
    print("""
         ^   ^
        (o) (o)
        (  -  )
        /  V  \\
        """)
    decision = int(input("¿Qué haces? -- Pelear (1) -- Encender luz (2) -- Observar (3): "))
    partida.menu_juego(decision)
else:
    print("Estás demasiado débil para continuar...")

print(f"\nJuego terminado. {nombre}, terminaste con {partida.vida} de vida y {partida.monedas} monedas.")   
