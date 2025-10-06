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
    global polyData

    polyStuffs = []
    polyData = []
    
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
        
        polyStuffs.append((verticies[0],verticies[1],verticies[2]))
        polyData.append([cubeId, cubeId + "01", color, matInfo])
        polyStuffs.append((verticies[1],verticies[2],verticies[3]))
        polyData.append([cubeId, cubeId + "02", color, matInfo])
        polyStuffs.append((verticies[4],verticies[5],verticies[6]))
        polyData.append([cubeId, cubeId + "03", color, matInfo])
        polyStuffs.append((verticies[5],verticies[6],verticies[7]))
        polyData.append([cubeId, cubeId + "04", color, matInfo])
        polyStuffs.append((verticies[0],verticies[1],verticies[4]))
        polyData.append([cubeId, cubeId + "05", color, matInfo])
        polyStuffs.append((verticies[4],verticies[5],verticies[1]))
        polyData.append([cubeId, cubeId + "06", color, matInfo])
        polyStuffs.append((verticies[6],verticies[7],verticies[2]))
        polyData.append([cubeId, cubeId + "07", color, matInfo])
        polyStuffs.append((verticies[2],verticies[3],verticies[7]))
        polyData.append([cubeId, cubeId + "08", color, matInfo])
        polyStuffs.append((verticies[0],verticies[4],verticies[6]))
        polyData.append([cubeId, cubeId + "09",color, matInfo])
        polyStuffs.append((verticies[0],verticies[2],verticies[6]))
        polyData.append([cubeId, cubeId + "10", color, matInfo])
        polyStuffs.append((verticies[1],verticies[5],verticies[7]))
        polyData.append([cubeId, cubeId + "11",color, matInfo])
        polyStuffs.append((verticies[3],verticies[1],verticies[7]))
        polyData.append([cubeId, cubeId + "12", color, matInfo])
        
    cubeBackend.polygons = polyStuffs
    cubeBackend.polyInfo = polyData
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

