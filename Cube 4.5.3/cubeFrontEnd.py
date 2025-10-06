from createObject import *
from cubeBackend import *
import turtle
import time
#import line_profiler


turtle.colormode(255)

resInput = 100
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

createLight((3,3,.5),(193, 237, 157),60)


#createLight((2,3,1),(91,189,187),30)



countii = 0

#@line_profiler.profile
def main():
    for i in range(20):
        for indexY in range(resolution[1]):
            for indexX in range(resolution[0]):
                pen3.up()
                penPosX = int(-150+width*indexX)
                penPosY = int(150-width*indexY)
                pen3.goto((penPosX,penPosY))

                xRot = ((3*pi)/4)-((pi/2)*(indexX/resolution[0]))

                zRot = ((pi)/4)-((pi/2)*(indexY/resolution[1]))

                dirX = math.cos(xRot)
                dirY = math.sin(xRot)
                dirZ = math.sin(zRot)
                pencolor = renderPixel((0,0,0),(dirX,1, dirZ))
                try:
                    pen3.color(pencolor)
                except:
                    pass
                pen3.goto((penPosX-(width/2),penPosY+(height/2)))
                pen3.down()
                pen3.begin_fill()
                pen3.goto((penPosX+(width/2),penPosY+(height/2)))
                pen3.goto((penPosX+(width/2),penPosY-(height/2)))
                pen3.goto((penPosX-(width/2),penPosY-(height/2)))
                pen3.goto((penPosX-(width/2),penPosY+(height/2)))
                pen3.end_fill()
            turtle.update()
        input()


        rotCount += 10
        if i < 19:
            pen3.clear()

main()
window.exitonclick()