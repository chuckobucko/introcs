from p5 import *
import random

circle = {
    'xpos' : mouse_x,
    'ypos' : mouse_y, 
    'radius': 30
}

def setup():
   size(600, 600) # sets the size of the window
   title("circle") # sets the title of the window
   stroke(255)
    
def draw():
    fill(random.randint(1,255),random.randint(1,255),random.randint(1,255) )
    circle(circle['xpos'],circle['ypos'],circle['radius'])

run()