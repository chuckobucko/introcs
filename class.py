from p5 import *

class Player:
  def __init__(self, name, color):
    self.name = name
    self.status = "alive"
    self.x = 100
    self.y = 100
    self.r = 50
    self.color = color

  def move_right(self):
    self.x += 5
  def move_left(self):
     self.x -= 5

  def drawcircle(self):
     circle(self.x,self.y,self.r)
  def kill(self):
    self.color = "red"
    self.status = "dead"

alon = Player("Alon", "green")
nicolas = Player("Nicolas", "blue")

def setup():
    size(600,600)
    
def draw():
    background(200)
    nicolas.drawcircle()
def key_pressed():
    if key == 'RIGHT':
      nicolas.move_right()
    if key == 'LEFT':
        nicolas.move_left()
run()