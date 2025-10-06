from createCube import *
from cubeBackend import *
import turtle
import time

resInput = int(input("What would you like the resolution to be? "))

resolution = (resInput,resInput)

window = turtle.Screen()

width = 300/resolution[0]
height = width


window.register_shape("bar", ((width / 2, 0), (-width / 2, 0), (-width / 2, height), (width / 2, height)))

turtle.tracer(0)
pen3 = turtle.Turtle()
pen3.width(0)
pen3.speed(600)
pen3.up()
pen3.goto(200,0)
pen3.shape("bar")



pi = math.pi

rotCount = 20


creatCube("pikmin",1.5,position=(0,4,-1) , rotation=(10,10,10))

creatCube("pikmin2",1.5,position=(0,4.1,1) , rotation=(50,10,10))


for i in range(20):
    for indexY in range(resolution[1]):
        for indexX in range(resolution[0]):
            pen3.goto(int(-150+width*indexX),int(150-width*indexY))
            dirX = math.cos(
                ((3*pi)/4)-
                ((pi/2)*(indexX/resolution[0])))
            dirZ = math.sin(
                ((3*pi)/4)-
                ((pi/2)*(indexY/resolution[1])))
            dirY = math.sin(
                ((pi)/4)-
                ((pi/2)*(indexY/resolution[1])))
            color = renderPixel((0,.3,0),(dirX,1, dirY))
            pen3.color(color[1])
            pen3.stamp()
            turtle.update()
    input()
    updateCube("pikmin",(rotCount,rotCount,rotCount), True)
    updateCube("pikmin2",(-rotCount,-rotCount,-rotCount))
    
    rotCount += 10
    if i < 19:
        pen3.clear()
    
window.exitonclick()