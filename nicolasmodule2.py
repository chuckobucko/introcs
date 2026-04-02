from p5 import *
import time
import random

c1 = []
c2 = [] 

interactive = {
     'amount': 15
}

#from katy: this is really cool!! Im not sure how to help you soft code this but if you want to add more features maybe:
# have something happen when all of the red circles combine with a blue circle? or maybe have some user interaction.
#like can they change the color?? what if the cirlces kind of follow the mouse? what happenes if 2 combined circles hit each other? what if it like MEGA combines into a bigger one

def setup():
    size(600, 600) 
    interactive['amount'] = input("pls pick how many balls on each side. ")

def draw():
    
    background(67,160,60)
    # stats for the boxes and circle  
    if len(c1) < int(interactive['amount']): #I like this! very organized.
        #idk if this applies but one thing Matt said is to make dictionaries for the different properties and then a list to hold the different dictionaries
        #idk if this would work for this tho
        c1.append({ 
            'x': random.randint(20, 50), 
            'y': random.randint(20, 50),
            'r': 50,
            'dx' : random.randint(1, 10),
            'dy' : random.randint(1, 10),
            'collided' : False

        })
    if len(c2) < int(interactive['amount']):     
        c2.append({
            'x': random.randint(550, 580),
            'y': random.randint(550, 580),
            'r': 30,
            'dx' : random.randint(-10, -1),
            'dy' : random.randint(-10, -1),
            'collided' : False,
            'toFollow' : None
        })
    

    for blue1 in c1:
        fill(100,200,255)
        circle((blue1['x'], blue1['y']), blue1['r'])
        blue1['x'] += blue1['dx']
        blue1['y'] += blue1['dy']
        if blue1['x'] + blue1['r']/2 > 650 or blue1['x'] < -50:
                blue1['dx'] *= -1
        if blue1['y'] + blue1['r']/2 > 650 or blue1['y'] < -50:
                blue1['dy'] *= -1
        
            

    for red1 in c2:
        fill(234, 2, 24)
        circle((red1['x'], red1['y']), red1['r']) 
        if red1['collided'] == False:
            red1['x'] += red1['dx']
            red1['y'] += red1['dy']
            if red1['x'] + red1['r']/2 > 650 or red1['x'] < -50:
                red1['dx'] *= -1
            if red1['y'] + red1['r']/2 > 650 or red1['y'] < -50:
                    red1['dy'] *= -1
        else:
             red1['x'] = red1['toFollow']['x']
             red1['y'] = red1['toFollow']['y']

    # collision checker - katy: THIS IS SO COOL
    for blue1 in c1:
        for red1 in c2: 
            if (((red1['x']-blue1['x'])**2+(red1['y']-blue1['y'])**2))**(1/2)<(red1['r']/2+blue1['r']/2) and red1['collided'] == False and blue1['collided'] == False:
                red1['toFollow'] = blue1
                red1['dx'] = red1['toFollow']['dx'] 
                red1['dy'] = red1['toFollow']['dy']
                red1['x'] = red1['toFollow']['x']
                red1['y'] = red1['toFollow']['y']
                red1['collided']=True
                blue1['collided']=True
            else:
                 pass
        for blue2 in c1:
            if blue2 == blue1:
                  pass
            elif ((blue2['x']-blue1['x'])**2+(blue2['y']-blue1['y'])**2)**(1/2)<(blue2['r']) and blue2['collided']==True and blue1['collided']==True:
                # blue2['dx'] = -1 * blue2['dx']
                blue1['dx'] = -1 * blue1['dx']
                blue1['dy'] = -1 * blue1['dy']
                # blue2['dy'] = -1 * blue2['dy']

                blue1['x'] += 10
                blue2['x'] -= 10


            else:
                 pass
            
def resetSketch():
    global c1, c2
    c1.clear()
    c2.clear()
    interactive['amount'] = input("pls pick how many balls on each side. ")

def key_pressed(event):
    print("hirehgoiergh")
    resetSketch()


run()
 
