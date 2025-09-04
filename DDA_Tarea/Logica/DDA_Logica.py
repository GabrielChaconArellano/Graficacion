
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import interfaz_pygame.Interfaz_DDA as Interfaz

def DDA_():
    x0,y0,x1,y1=499,499,0,0
    steps,x_inc,y_inc=variables_inicio(x0,y0,x1,y1)
    Interfaz.interfaz_py(x0,y0,x1,y1,steps,x_inc,y_inc)

    return

def variables_inicio(x0,y0,x1,y1):
    D_x = x1 - x0
    D_y = y1 - y0
    steps =  max(abs(D_x),abs(D_y))
    x_inc = D_x/steps
    y_inc = D_y/steps
    
    return steps,x_inc,y_inc
""" def proceso(steps,x0,y0,x_inc,y_inc):
  x=x0
  y=y0
  i=0
  for i in range(steps+1):
    x+=x_inc
    y+=y_inc
    i+=1
  return round(x),round(y)
  
  """
if __name__ == "__main__":
     DDA_()

    
