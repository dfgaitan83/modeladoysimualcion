#unica recomendacion de mi juego es que pause para activar la celulas bueno prof

#1.hice la importación de librerias para poder hacer el juego de la vida 
import pygame
import numpy as np
import time
#------------------------------------------------------------------
# Colores del juego de la vida que toca colocar
GRAY = (128, 128, 128)   # Líneas de la cuadrícula 
bg = (255, 255, 255)     # Fondo blanco 
COLOR_VIVA = (0, 0, 0)   # Celda viva con color negro
COLOR_MUERTA = (200, 200, 200)  # Celda muerta con color gris 

#------------------------------------------------------------------
# 2. CREAR LA PANTALLA DEL JUEGO
pygame.init() # aqui incialice el juego, para poder utilizar el pygame
width, height = 1300, 800
ventanajvida = pygame.display.set_mode((width, height))
#-------------------------------------------------------------------
# 3.titulo de la ventana:
pygame.display.set_caption("Juego de la vida - REALIZADO POR DANIEL FELIPE GAITAN GARZON")


#------------------------------------------------------------------
# 4.Tamaño de celda para la cuadrícula
tamañoceld = 30
nxC = width // tamañoceld
nyC = height // tamañoceld
#5.estado de la celula en el juego
estadoDJuego = np.zeros((nxC, nyC))
# este es para hacer un palito xd  algo asi como una cruz 
estadoDJuego[5,3] = 1
estadoDJuego[5,4] = 1
estadoDJuego[5,5] = 1

# haber si funcionaba el planeador haber si las reglas me son utiles 
direcprueba_x = 21
direcprueba_y = 21
estadoDJuego[1+direcprueba_x, 0+direcprueba_y] = 1
estadoDJuego[2+direcprueba_x, 1+direcprueba_y] = 1
estadoDJuego[0+direcprueba_x, 2+direcprueba_y] = 1
estadoDJuego[1+direcprueba_x, 2+direcprueba_y] = 1
estadoDJuego[2+direcprueba_x, 2+direcprueba_y] = 1

pauseExect = False # esta me sirve para pausar el juego con una tecla mas adelante se muestra para hacer eso

# Función para dibujar cuadrícula
def dibujar_cuadricula():
    for x in range(0, width, tamañoceld):
        pygame.draw.line(ventanajvida, GRAY, (x, 0), (x, height))
    for y in range(0, height, tamañoceld):
        pygame.draw.line(ventanajvida, GRAY, (0, y), (width, y))


#7 Bucle principal para no tener el problema que se me presento que se me cerraba la ventana 
running = True
while running:
    ventanajvida.fill(bg)# Fondo
    time.sleep(0.1)
    ev = pygame.event.get() 


    for event in ev:# estas tres lineas es parte del codigo que me sirvio para hacer un pause con cualquier tecla gracias a la libreria pygame 
        if event.type == pygame.KEYDOWN:
            pauseExect = not pauseExect
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Posición del click
            posX, posY = pygame.mouse.get_pos()
            celdaX, celdaY = int(posX / tamañoceld), int(posY / tamañoceld)

            estadoDJuego[celdaX, celdaY] = 1 - estadoDJuego[celdaX, celdaY]
        elif event.type == pygame.QUIT:
            running = False
#Aqui yo traje el estado el juego para calcular los vecinos 
    nuevo_estado = np.copy(estadoDJuego)
    
    dibujar_cuadricula()

#8.Regla para vecinos que hay cercanos,(con coordenadas) las implemente con un arreglo
    for x in range(nxC):
        for y in range(nyC):

            if not pauseExect:# esta tambien me sirvio para pausar el juego
                # para contar vecinos
                nrodvecinos = (
                    estadoDJuego[(x - 1) % nxC, (y - 1) % nyC] +
                    estadoDJuego[(x)     % nxC, (y - 1) % nyC] +
                    estadoDJuego[(x + 1) % nxC, (y - 1) % nyC] +
                    estadoDJuego[(x - 1) % nxC, (y)     % nyC] +
                    estadoDJuego[(x + 1) % nxC, (y)     % nyC] +
                    estadoDJuego[(x - 1) % nxC, (y + 1) % nyC] +
                    estadoDJuego[(x)     % nxC, (y + 1) % nyC] +
                    estadoDJuego[(x + 1) % nxC, (y + 1) % nyC]
                )
    # Aqui ve dentro de esta documentación vemos la reglas

                #regla 1    
                if estadoDJuego[x, y] == 0 and nrodvecinos == 3:
                    nuevo_estado[x, y] = 1
                #regla2    
                elif estadoDJuego[x, y] == 1 and (nrodvecinos < 2 or nrodvecinos > 3):
                    nuevo_estado[x, y] = 0

            # Polígono de la celda
            poligono = [
                    (x * tamañoceld,     y * tamañoceld),
                    ((x + 1) * tamañoceld, y * tamañoceld),
                    ((x + 1) * tamañoceld, (y + 1) * tamañoceld),
                    (x * tamañoceld,     (y + 1) * tamañoceld)
                ]

            # Dibujar celda
            if nuevo_estado[x, y] == 1:
                pygame.draw.polygon(ventanajvida, COLOR_VIVA, poligono, 0)
            else:
                pygame.draw.polygon(ventanajvida, COLOR_MUERTA, poligono, 1)

    estadoDJuego = np.copy(nuevo_estado)
    pygame.display.update()

pygame.quit()

