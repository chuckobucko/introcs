from p5 import *
sizes = {
  'width' : 640,
  'height' : 360
}

my_line = {
    'y': 0,
    'x': 0,
    'length': sizes['width'],
    'speed': 1
}

# setup function is run ONCE when the display window is initialized
def setup():
  size(sizes['width'], sizes['height']) # sets the size of the window
  title("first p5") # sets the title of the window
  stroke(255) # sets the stroke color to white
  # no_stroke() # sets drawing default to no stroke
  # background(220) # sets the background color

# the draw function is run continuously at 60Hz until the program stops
def draw():
  background(0)
  my_line['y'] = my_line['y'] - my_line['speed']
  if my_line['y'] < 0:
    my_line['y'] = sizes['height']
  line((my_line['x'], my_line['y']), (my_line['length'], my_line['y']))

run()