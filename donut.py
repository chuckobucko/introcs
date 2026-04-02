from p5 import *
import random

circe = {
    'xpos' : 0,
    'ypos' : 0, 
    'radius': 30
}



sizes={
'width' : 640,
'height': 360,
'sprinkle' : 20
}



def setup():
    size(sizes['width'], sizes['height']) 
    title("first p5") 
    stroke(255) 
    

def draw():
  background(0)
  fill(223, 140, 67)
  ellipse(320, 175, 200, 100)
  fill(248, 117, 214)
  ellipse(320, 160, 200, 100)
  fill(0)
  ellipse(320, 160, 75, 30)
  fill(158, 180, 20)
  circle(mouse_x, mouse_y, sizes['sprinkle'])
  circle(circe['xpos'], circe['ypos'], sizes['sprinkle'])

      
    
     
def key_pressed(event):
    if event.key == 'e':
        sizes['sprinkle'] += 5
    elif event.key == 'q':
        sizes['sprinkle'] -= 5

def mouse_pressed(event):
    circe['xpos'] = mouse_x
    circe['ypos'] = mouse_y
    
run()