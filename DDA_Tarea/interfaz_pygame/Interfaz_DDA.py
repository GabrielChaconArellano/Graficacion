import pygame
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import Logica.DDA_Logica as DDa_Logica  # lo dejo, por si lo necesitas en otro lado

def _round_half_up(v: float) -> int:
    return int(v + 0.5) if v >= 0 else int(v - 0.5)

def interfaz_py(x0, y0, x1, y1, steps, x_inc, y_inc):
    pygame.init()
    W, H = 500, 500
    pantalla = pygame.display.set_mode((W, H))
    pygame.display.set_caption("DDA demo")
    clock = pygame.time.Clock()

    # Superficie para el rastro (no se limpia)
    trail = pygame.Surface((W, H), flags=pygame.SRCALPHA).convert_alpha()
    trail.fill((0, 0, 0, 0))

    # Estado de animación (usa floats y un contador i)
    x = float(x0)
    y = float(y0)
    i = 0  # paso actual

    cuadrado_inicio = pygame.Rect(x0, y0, 5, 5)
    cuadrado_meta   = pygame.Rect(x1, y1, 5, 5)
    run, move = True, True

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        if move:
            # Redondeo para dibujar
            px = _round_half_up(x)
            py = _round_half_up(y)

            # Dibuja rastro y mueve el cuadrado
            if 0 <= px < W and 0 <= py < H:
                pygame.draw.rect(trail, (255, 0, 0), (px, py, 2, 2))
            cuadrado_inicio.x = px
            cuadrado_inicio.y = py

            # Avanza UN paso por frame
            if i >= steps:
                move = False  # ya llegamos
            else:
                x += x_inc
                y += y_inc
                i += 1

        # Dibujar frame
        pantalla.fill((0, 0, 0))
        pantalla.blit(trail, (0, 0))
        pygame.draw.rect(pantalla, (255, 0, 0), cuadrado_inicio)
        pygame.draw.rect(pantalla, (0, 0, 225), cuadrado_meta)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    return None
