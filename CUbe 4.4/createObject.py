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

        shapeObj = shapes.get(cubeId)

        size = shapeObj.get("size")
        color = shapeObj.get("color")
        rotation = shapeObj.get("rotation")
        position = shapeObj.get("position")
        matInfo_ = shapeObj.get("materialQualities")
        matInfo = []
        for mat in matInfo_:
            matInfo.append(matInfo_.get(mat))

        verticies = []
        verticies.append(
            [-.5*size,
            .5*size,
            .5*size
            ]
        )
        verticies.append(
            [.5*size,
            .5*size,
            .5*size
            ]
        )
        verticies.append(
            [-.5*size,
            .5*size,
            -.5*size
            ]
        )
        verticies.append(
            [.5*size,
            .5*size,
            -.5*size
            ]
        )
        verticies.append(
            [-.5*size,
            -.5*size,
            .5*size
            ]
        )
        verticies.append(
            [.5*size,
            -.5*size,
            .5*size
            ]
        )
        verticies.append(
            [-.5*size,
            -.5*size,
            -.5*size
            ]
        )
        verticies.append(
            [.5*size,
            -.5*size,
            -.5*size
            ]
        )
        
        vCount = 0
        for vert in verticies:
            verticies[vCount] = np.add(
                rotateVectors(
                    rotateVectors(
                        rotateVectors(
                            vert,rotation[0],"x"
                        ),rotation[1],"y"
                    ),rotation[2],"z"
                ),position
            ).tolist()
            
            vCount += 1
        
        polyStuffs.append((verticies[0],verticies[1],verticies[2]))#side Front 1
        polyStuffs.append((verticies[1],verticies[2],verticies[3]))#side Front 2
        polyStuffs.append((verticies[4],verticies[5],verticies[6]))
        polyStuffs.append((verticies[5],verticies[6],verticies[7]))
        polyStuffs.append((verticies[0],verticies[1],verticies[4]))
        polyStuffs.append((verticies[4],verticies[5],verticies[1]))
        polyStuffs.append((verticies[6],verticies[7],verticies[2]))
        polyStuffs.append((verticies[2],verticies[3],verticies[7]))
        polyStuffs.append((verticies[0],verticies[4],verticies[6]))
        polyStuffs.append((verticies[0],verticies[2],verticies[6]))
        polyStuffs.append((verticies[1],verticies[5],verticies[7]))
        polyStuffs.append((verticies[3],verticies[1],verticies[7]))

        for cc in range(12):
            cubeBackend.polyInfo.append([cubeId, cc, color, matInfo[0],matInfo[1]])
        
    cubeBackend.polygons = polyStuffs
    print(polyData)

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

