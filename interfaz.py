# interfaz.py
import pygame
from config import ANCHO, ALTO, DORADO, TEXTO_OSCURO, DATOS_FIESTA

class InterfazInvitacion:
    def __init__(self):
        self.fuente_titulo = pygame.font.SysFont("georgia", 24)
        self.fuente_nombre = pygame.font.SysFont("georgia", 68, bold=True, italic=True)
        self.fuente_texto = pygame.font.SysFont("georgia", 18)
        self.fuente_destacada = pygame.font.SysFont("georgia", 22, bold=True)
        self.fuente_chica = pygame.font.SysFont("georgia", 15, italic=True)

    def _dibujar_centrado(self, pantalla, texto, fuente, color, y):
        render = fuente.render(texto, True, color)
        rect = render.get_rect(center=(ANCHO // 2, y))
        pantalla.blit(render, rect)

    def dibujar(self, pantalla):
        # Marcos dorados
        pygame.draw.rect(pantalla, DORADO, (20, 20, ANCHO - 40, ALTO - 40), 2)
        pygame.draw.rect(pantalla, DORADO, (28, 28, ANCHO - 56, ALTO - 56), 1)

        # Textos principales
        self._dibujar_centrado(pantalla, DATOS_FIESTA["titulo"], self.fuente_titulo, DORADO, 150)
        self._dibujar_centrado(pantalla, DATOS_FIESTA["nombre"], self.fuente_nombre, DORADO, 230)

        self._dibujar_centrado(pantalla, DATOS_FIESTA["mensaje_1"], self.fuente_texto, TEXTO_OSCURO, 340)
        self._dibujar_centrado(pantalla, DATOS_FIESTA["mensaje_2"], self.fuente_texto, TEXTO_OSCURO, 368)

        # Línea separadora
        pygame.draw.line(pantalla, DORADO, (120, 420), (ANCHO - 120, 420), 1)

        # Fecha y lugar
        self._dibujar_centrado(pantalla, DATOS_FIESTA["fecha"], self.fuente_destacada, DORADO, 480)
        self._dibujar_centrado(pantalla, DATOS_FIESTA["hora"], self.fuente_destacada, DORADO, 515)
        self._dibujar_centrado(pantalla, DATOS_FIESTA["salon"], self.fuente_destacada, TEXTO_OSCURO, 590)
        self._dibujar_centrado(pantalla, DATOS_FIESTA["direccion"], self.fuente_texto, TEXTO_OSCURO, 622)

        # Cierre
        self._dibujar_centrado(pantalla, DATOS_FIESTA["cierre_1"], self.fuente_texto, TEXTO_OSCURO, 690)
        self._dibujar_centrado(pantalla, DATOS_FIESTA["cierre_2"], self.fuente_texto, TEXTO_OSCURO, 715)
        self._dibujar_centrado(pantalla, DATOS_FIESTA["confirmacion"], self.fuente_chica, DORADO, 750)
