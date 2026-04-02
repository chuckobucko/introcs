from p5 import *
import random
r = [] 


def setup():
    size(670, 670)
def draw():
    r.append({
        'x': random.randint(0, 670),
        'y': random.randint(0, 670),
        'w': random.randint(0, 67),
        'h': random.randint(0, 67),
        'dx' : random.randint(-10, 10),
        'dy' : random.randint(-10, 10)
    })
    background(0)
    for i in r:
        rect((i['x'], i['y']), i['w'], i['h'])
        i['x'] += i['dx']
        i['y'] += i['dy']
        if i['x'] + i['w'] > 670 or i['x'] < 0:
            i['dx'] *= -1
        if i['y'] + i['h'] > 670 or i['y'] < 0:
            i['dy'] *= -1
        if len(r) > 20: 
            r.pop(0)
run()
