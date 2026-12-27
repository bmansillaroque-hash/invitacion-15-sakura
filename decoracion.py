# decoracion.py
import pygame
import math
from config import ANCHO, ALTO, DORADO

# Colores específicos para las ramas y flores
MARRON_RAMA = (112, 82, 74)
ROSA_FLOR_1 = (255, 192, 203)
ROSA_FLOR_2 = (255, 160, 180)
CENTRO_FLOR = (255, 225, 130)

def dibujar_flor(pantalla, x, y, radio=10):
    """Dibuja una flor de sakura de 5 pétalos en (x, y)."""
    for i in range(5):
        angulo = math.radians(i * 72 - 90)
        px = x + math.cos(angulo) * radio
        py = y + math.sin(angulo) * radio
        color = ROSA_FLOR_1 if i % 2 == 0 else ROSA_FLOR_2
        pygame.draw.circle(pantalla, color, (int(px), int(py)), int(radio * 0.65))
    # Centro dorado suave de la flor
    pygame.draw.circle(pantalla, CENTRO_FLOR, (int(x), int(y)), max(2, int(radio * 0.35)))

def dibujar_ramas_sakura(pantalla):
    """Dibuja ramas decorativas de cerezo en las esquinas."""
    # --- Rama superior izquierda ---
    pygame.draw.line(pantalla, MARRON_RAMA, (0, 120), (140, 45), 6)
    pygame.draw.line(pantalla, MARRON_RAMA, (70, 82), (185, 95), 4)
    pygame.draw.line(pantalla, MARRON_RAMA, (110, 60), (220, 30), 3)

    flores_sup_izq = [
        (35, 100, 11), (85, 72, 13), (135, 45, 10),
        (160, 88, 9), (190, 96, 8), (215, 34, 10), (55, 130, 8)
    ]
    for fx, fy, r in flores_sup_izq:
        dibujar_flor(pantalla, fx, fy, r)

    # --- Rama inferior derecha ---
    pygame.draw.line(pantalla, MARRON_RAMA, (ANCHO, ALTO - 130), (ANCHO - 140, ALTO - 50), 6)
    pygame.draw.line(pantalla, MARRON_RAMA, (ANCHO - 65, ALTO - 90), (ANCHO - 175, ALTO - 105), 4)

    flores_inf_der = [
        (ANCHO - 30, ALTO - 110, 12), (ANCHO - 90, ALTO - 76, 13),
        (ANCHO - 140, ALTO - 50, 10), (ANCHO - 165, ALTO - 102, 9),
        (ANCHO - 55, ALTO - 140, 8)
    ]
    for fx, fy, r in flores_inf_der:
        dibujar_flor(pantalla, fx, fy, r)

    # --- Pequeña flor central en la línea divisoria ---
    dibujar_flor(pantalla, ANCHO // 2, 420, 8)
