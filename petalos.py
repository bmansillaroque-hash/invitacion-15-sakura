# petalos.py
import pygame
import random
import math
from config import ANCHO, ALTO, ROSA_PETALO_1, ROSA_PETALO_2, ROSA_PETALO_3

class Petalo:
    def __init__(self):
        self.reiniciar(inicio=True)

    def reiniciar(self, inicio=False):
        self.x = random.randint(-50, ANCHO + 50)
        self.y = random.randint(-ALTO, 0) if inicio else random.randint(-40, -10)
        self.tamano = random.randint(6, 14)
        self.velocidad_y = random.uniform(1.0, 2.5)
        self.velocidad_x = random.uniform(-0.8, 0.8)
        self.angulo = random.uniform(0, 360)
        self.vel_rotacion = random.uniform(-2, 2)
        self.oscilacion = random.uniform(0, math.pi * 2)
        self.color = random.choice([ROSA_PETALO_1, ROSA_PETALO_2, ROSA_PETALO_3])

    def mover(self):
        self.y += self.velocidad_y
        self.oscilacion += 0.03
        self.x += self.velocidad_x + math.sin(self.oscilacion) * 0.8
        self.angulo += self.vel_rotacion

        if self.y > ALTO + 20 or self.x > ANCHO + 60 or self.x < -60:
            self.reiniciar()

    def dibujar(self, superficie):
        petalo_surf = pygame.Surface((self.tamano * 2, self.tamano * 2), pygame.SRCALPHA)
        pygame.draw.ellipse(petalo_surf, self.color, (0, self.tamano // 2, self.tamano * 1.6, self.tamano))
        rotado = pygame.transform.rotate(petalo_surf, self.angulo)
        rect = rotado.get_rect(center=(int(self.x), int(self.y)))
        superficie.blit(rotado, rect)

def crear_petalos(cantidad=45):
    return [Petalo() for _ in range(cantidad)]
