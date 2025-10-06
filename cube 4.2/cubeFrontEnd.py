from createObject import *
from cubeBackend import *
import turtle
import time

turtle.colormode(255)

resInput = 50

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



creatCube(
    {
    "cubeID":"pikmin",
    "size":1.5,
    "color":(108, 212, 85),
    "position":(0,4,-1),
    "rotation":(10,10,10),
    "materialQualities":{
        "absorption":.7,
        "reflectiveness":0
    }
}, "pikmin"
)

creatCube(
    {
    "cubeID":"pikmin2",
    "size":1.5,
    "color":(123, 66, 166),
    "position":(0,4.1,1),
    "rotation":(50,80,10),
    "materialQualities":{
        "absorption":.7,
        "reflectiveness":0
    }
}, "pikmin2"
)

creatCube(
    {
    "cubeID":"pikmin3",
    "size":12,
    "color":(159, 179, 164),
    "position":(0,4.1,1),
    "rotation":(0,0,0),
    "materialQualities":{
        "absorption":.7,
        "reflectiveness":0
    }
}, "pikmin3"
)


createLight((2,3,1),(255,0,0),12)

updateFrame()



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
            
            pencolor = renderPixel((0,.3,0),(dirX,1, dirY))
            pen3.color(pencolor)
            pen3.stamp()
            turtle.update()
    input()
    updateCube("pikmin","rotation",(rotCount,rotCount,rotCount))
    updateCube("pikmin2","rotation",(-rotCount,-rotCount,-rotCount))
    updateFrame()
    
    rotCount += 10
    if i < 19:
        pen3.clear()
    
window.exitonclick()