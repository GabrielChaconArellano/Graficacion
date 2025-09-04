import pygame
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import Logica.Bresnham as BrL

def interfaz_py(x0,y0,x1,y1,p,dy,dx,sx,sy):
    pygame.init()
    W, H = 500, 500
    pantalla = pygame.display.set_mode((W, H))
    pygame.display.set_caption("Bresenham demo")
    clock = pygame.time.Clock()
    
    # Superficie para el rastro (no se limpia)
    trail = pygame.Surface((W, H), flags=pygame.SRCALPHA)
    trail = trail.convert_alpha()
    trail.fill((0, 0, 0, 0)) 

    cuadrado_inicio = pygame.Rect(x0, y0, 5, 5) 
    cuadrado_meta   = pygame.Rect(x1, y1, 5, 5)

    run, move = True, True

    
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        if move:
            
            if (x0, y0) == (x1, y1):
                move = False
            else:
                print(x0, y0, p)
                x0, y0, p = BrL.move(x0, y0, p, dy, dx,sx,sy)
                cuadrado_inicio.x = x0
                cuadrado_inicio.y = y0
                

                # 👇 Aquí dibujamos el rastro permanente
                pygame.draw.rect(trail, (255, 0, 0), (x0, y0, 2, 2))

        # Dibujar frame
        pantalla.fill((0, 0, 0)) 
        pantalla.blit(trail, (0, 0)) 
        pygame.draw.rect(pantalla, (255, 0, 0), cuadrado_inicio)  
        pygame.draw.rect(pantalla, (0, 0, 225), cuadrado_meta) 
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

    return None