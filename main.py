# main.py
import pygame
import sys
from config import ANCHO, ALTO, FPS, TITULO_VENTANA, ROSA_FONDO
from petalos import crear_petalos
from interfaz import InterfazInvitacion
from decoracion import dibujar_ramas_sakura
from boton import BotonConfirmar

def main():
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption(TITULO_VENTANA)
    reloj = pygame.time.Clock()

    interfaz = InterfazInvitacion()
    petalos = crear_petalos(45)
    boton = BotonConfirmar(y=732)

    ejecutando = True
    while ejecutando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False
            boton.manejar_evento(evento)

        pantalla.fill(ROSA_FONDO)
        interfaz.dibujar(pantalla)
        dibujar_ramas_sakura(pantalla)
        boton.dibujar(pantalla)

        for petalo in petalos:
            petalo.mover()
            petalo.dibujar(pantalla)

        pygame.display.flip()
        reloj.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
