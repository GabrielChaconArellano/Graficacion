import sys
import os

# Agregar el directorio raíz al path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import interfaz_pygame.Interfaz_Bresenham as intefaz


def Bresnham():
 while True:
    try:
      x0 = int(input("Elige X0: ")) #coordenadas iniciales x0 y y0, 
      y0 = int(input("Elige Y0: "))
      x1 = int(input("Elige X1: ")) #Coordenadas a donde vamos
      y1 = int(input("Elige Y1: ")) 
      break  
    except ValueError:
        print("Error: Debes ingresar solo números enteros o Numeros")



 dy, dx, p,sx,sy = calcular_valores(x0,y0,x1,y1)
 print("Coordenadas:", x0, y0, x1, y1, dy, dx, p)
 """ interfaz_pygame.interfaz_Bresenham.interfaz_py(x0,y0,x1,y1,p,dy,dx) """
 intefaz.interfaz_py(x0,y0,x1,y1,p,dy,dx,sx,sy)

 return 

 #Comparacion de P 
def move(x0,y0,p, dy, dx,sx,sy):
 if p >= 0:
     x0,y0,p = Mayor_P(x0,y0,p, dy, dx,sx,sy)

 else : 
   if p < 0:
    x0,y0,p = Menor_P(x0,y0,p,dx,dy,sx,sy)

 return x0,y0,p

#Cambiar posicion

def Mayor_P(x0,y0,p, dy, dx,sx,sy):
 x0+=sx
 y0+=sy
 if(dx>dy):
  p = p + (2*dy) - (2*dx)
 else:
   p = p + (2*dx) - (2*dy)
   
 return x0,y0,p

def Menor_P(x0,y0,p,dx,dy,sx,sy):
 
 if(dx>dy):
  x0+=sx
  p = p + (2*dy)
 else:
   y0+=sy
   p = p + (2*dx)

 return x0,y0,p

#Valores principales
def calcular_valores(x0,y0,x1,y1):
 sx = 1 if x1 > x0 else -1
 sy = 1 if y1 > y0 else -1
 dy = abs(y1-y0)
 dx = abs(x1-x0)
 if(dx>dy):
    p = (2*dy)-dx
 else: 
   p = (2*dx)-dy
 return  dy,dx,p,sx,sy
 
 
if __name__ == "__main__":
    Bresnham()
