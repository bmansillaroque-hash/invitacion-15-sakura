# boton.py
import pygame
from config import ANCHO, DORADO, ROSA_PETALO_2, TEXTO_OSCURO

class BotonConfirmar:
    def __init__(self, y=735, ancho=220, alto=40):
        self.rect = pygame.Rect((ANCHO - ancho) // 2, y, ancho, alto)
        self.fuente = pygame.font.SysFont("georgia", 16, bold=True)
        self.confirmado = False

    def manejar_evento(self, evento):
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.rect.collidepoint(evento.pos):
                self.confirmado = True

    def dibujar(self, pantalla):
        mouse_pos = pygame.mouse.get_pos()
        encima = self.rect.collidepoint(mouse_pos)

        # Cambia el color si el mouse pasa por arriba o si ya confirmó
        if self.confirmado:
            color_fondo = DORADO
            color_texto = (255, 255, 255)
            texto = "¡Asistencia confirmada!"
        elif encima:
            color_fondo = ROSA_PETALO_2
            color_texto = TEXTO_OSCURO
            texto = "Confirmar asistencia"
        else:
            color_fondo = (255, 255, 255)
            color_texto = DORADO
            texto = "Confirmar asistencia"

        pygame.draw.rect(pantalla, color_fondo, self.rect, border_radius=12)
        pygame.draw.rect(pantalla, DORADO, self.rect, width=2, border_radius=12)

        render = self.fuente.render(texto, True, color_texto)
        pantalla.blit(render, render.get_rect(center=self.rect.center))
