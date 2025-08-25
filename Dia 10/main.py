import pygame
import random
import math
from pygame import mixer

# Inicializar juego
pygame.init()

# Crear pantalla y ponerle medidas
pantalla = pygame.display.set_mode((800, 600))

# Crear título
pygame.display.set_caption("Invasión espacial")

# Crear ícono
icono = pygame.image.load("ovni.png")
pygame.display.set_icon(icono)
fondo = pygame.image.load("Fondo (1).jpg")

#Agregar música
mixer.music.load("MusicaFondo.mp3")
mixer.music.set_volume(0.5)
mixer.music.play(-1)


# Variables del jugador
imagen_jugador = pygame.image.load("cohete.png")
jugador_x = 368
jugador_Y = 500
jugador_x_cambio = 0

#variables del enemigo
imagen_enemigo = []
enemigo_x = []
enemigo_Y = []
enemigo_x_cambio = []
enemigo_Y_cambio = []
cantidad_enemigos = 8

for e in range(cantidad_enemigos):
    imagen_enemigo.append(pygame.image.load("enemigo.png"))
    enemigo_x.append(random.randint(0, 736))
    enemigo_Y.append(random.randint(50, 200))
    enemigo_x_cambio.append( 0.1)
    enemigo_Y_cambio.append(50)


# Variables de la bala
imagen_bala = pygame.image.load("bala.png")
bala_x = 0
bala_Y = 500
bala_x_cambio = 0
bala_Y_cambio = 3
bala_visible = False

# Puntaje
puntaje = 0
fuente = pygame.font.Font("freesansbold.ttf", 32)
texto_x = 10
texto_Y = 10

# Texto final de juego
fuente_final = pygame.font.Font("freesansbold.ttf", 40)

def texto_final():
    mi_fuente_final = fuente_final.render("JUEGO TERMINADO", True, (255, 255, 255))
    pantalla.blit(mi_fuente_final, (60, 200))

"FUNCIONES"
# Función para mostrar puntaje
def mostrar_puntaje(x, y):
    texto = fuente.render(f"Puntaje: {puntaje}", True, (255, 255, 255))
    pantalla.blit(texto, (x, y))


# Función jugador
def jugador(x,y):
    pantalla.blit(imagen_jugador, (x, y))


# Función enemigo
def enemigo(x,y, ene):
    pantalla.blit(imagen_enemigo[ene], (x, y))

# Función para disparar bala
def disparar_bala(x,y):
    global bala_visible
    bala_visible = True
    pantalla.blit(imagen_bala, (x + 16, y + 10))

# Detectar colisiones
def hay_colisiones(x_1, y_1, x_2, y_2):
    distancia = math.sqrt(math.pow(x_1 - x_2, 2) + math.pow(y_2 - y_1, 2))
    if distancia < 27:
        return True
    else:
        return False

# Loop del juego - Darle X a la pantalla y finalizarla
se_ejecuta = True
while se_ejecuta:

    # Para cambiar imagen de fondo
    pantalla.blit(fondo, (0,0))
    #Para ponerle movimiento

    # Iterar eventos
    for evento in pygame.event.get():
        #evento cerrar el programa
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        # Evento para anunicar si se presionó una tecla
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                jugador_x_cambio = -1
            if evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 1
            if evento.key == pygame.K_SPACE:
                sonido_vala = mixer.Sound("disparo.mp3")
                sonido_vala.play()
                if not bala_visible:
                    bala_x = jugador_x
                    disparar_bala(bala_x, bala_Y)

        # Evento para verificar si han soltado una tecla
        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0

    # Modificar ubicación del juego
    jugador_x += jugador_x_cambio

    # Mantener dentro de los bordes AL JUGADOR
    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >= 736:
        jugador_x = 736

    # Modificar ubicación del enemigo
    for e in range(cantidad_enemigos):

        # Fin del juego
        if enemigo_Y[e] > 500:
            for k in range(cantidad_enemigos):
                enemigo_Y[k] = 1000
            texto_final()
            break

        enemigo_x[e] += enemigo_x_cambio[e]

    # Mantener dentro de los bordes al enemigo
        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e] = 1
            enemigo_Y[e] += enemigo_Y_cambio[e]
        elif enemigo_x[e] >= 736:
            enemigo_x_cambio[e] = -1
            enemigo_Y[e] += enemigo_Y_cambio[e]

        # Verificación de colision
        colision = hay_colisiones(enemigo_x[e], enemigo_Y[e], bala_x, bala_Y)
        if colision:
            sonido_colision = mixer.Sound("Golpe.mp3")
            sonido_colision.play()
            bala_Y = 500
            bala_visible = False
            puntaje += 1
            enemigo_x[e] = random.randint(0, 736)
            enemigo_Y[e] = random.randint(50, 200)

        enemigo(enemigo_x[e], enemigo_Y[e], e)

    # Movimiento bala
    if bala_Y <= -64:
        bala_Y = 500
        bala_visible = False

    if bala_visible:
        disparar_bala(bala_x, bala_Y)
        bala_Y -= bala_Y_cambio


    jugador(jugador_x, jugador_Y)

    mostrar_puntaje(texto_x, texto_Y)

    # Actualizar
    pygame.display.update()


