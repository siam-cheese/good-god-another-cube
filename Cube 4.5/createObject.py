import cubeBackend
import math
import numpy as np
import turtle


polyStuffs = []
polyData = []

shapes = {

}

polyID = [

]

polys = []




def rotateVectors(vect, rotation, rotAxis):
    rotation = math.radians(rotation)
    if rotAxis == "x":
        vect2 = (
            vect[0]*math.cos(rotation) - vect[1]*math.sin(rotation),
            vect[0]*math.sin(rotation) + vect[1]*math.cos(rotation),
            vect[2]
                )
    elif rotAxis == "y":
        vect2 = (
            vect[0],
            vect[1]*math.cos(rotation) - vect[2]*math.sin(rotation),
            vect[1]*math.sin(rotation) + vect[2]*math.cos(rotation)
                )
    elif rotAxis == "z":
        vect2 = (
            vect[0]*math.cos(rotation) - vect[2]*math.sin(rotation),
            vect[1],
            vect[0]*math.sin(rotation) + vect[2]*math.cos(rotation)
                )
    else:
        return vect
    return vect2

def creatCube(cubeStuffs,cubeID):
    shapes.update({
        cubeID:cubeStuffs
    })
    


def updateFrame():

    global polyStuffs

    polyStuffs = [] 
    
    for cubeId in shapes:
        pass

def createLight(Origin, color, intensity):
    cubeBackend.lightSources.append([Origin,color,intensity])
    pass

def updateCube(cubeId, changeWhat, changeVal):
    cubeInQ = shapes.get(cubeId)
    cubeInQ.update({
        changeWhat:changeVal
    })
    shapes.update(
        {cubeId:cubeInQ}
    )

