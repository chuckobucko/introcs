from p5 import *

def setup():
  size(720, 400) # Sets the screen to be 720 pixels wide and 400 pixels high
  no_stroke()

def draw():
  background(0)

  fill(204)
  triangle((18, 18), (18, 360), (81, 360))

  fill(102)
  rect((81, 81), 63, 63)

  fill(204)
  quad((189, 18), (216, 18), (216, 360), (144, 360))

  fill(r=255, g=10, b=100)
  ellipse((252, 144), 72, 72)

  fill(204)
  triangle((288, 18), (351, 360), (288, 360))

  fill(r=150, g=150, b=0)
  arc((479, 300), 280, 280, PI, TWO_PI)

run()