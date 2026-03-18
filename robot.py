import pygame
pygame.init()
screen=pygame.display.set_mode((600,600))

class Rectangle():
    def __init__(self,color,pos,width,height):
      self.pos=pos
      self.width=width
      self.height=height
      self.color=color
      self.surface=screen
    def draw(self):
      pygame.draw.rect(self.surface,self.color,(self.pos[0],self.pos[1],self.width,self.height))

robothead=Rectangle("grey",(188,70),200,170)   
robotmain=Rectangle("grey",(138,190),300,270)
roboteye=Rectangle("black",(218,90),50,40)
roboteyet=Rectangle("black",(318,90),50,40)
mouth=Rectangle("black",(268,140),60,40)
arm=Rectangle("grey",(428,239),150,40)
armt=Rectangle("grey",(8,239),150,40)
leg=Rectangle("grey",(198,390),40,150) 
legt=Rectangle("grey",(360,390),40,150) 

while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            exit()

    screen.fill("blue")
    robothead.draw()
    robotmain.draw()
    roboteye.draw()
    roboteyet.draw()
    mouth.draw()
    arm.draw()
    armt.draw()
    leg.draw()
    legt.draw()
    pygame.display.update()

