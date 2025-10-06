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

def creatCube(cubeId,size, color = "red",position = [0,2,0], rotation = (0,0,0)):
    shapes.update({
        cubeId:{
            "color": color,
            "rotation": rotation,
            "size": size,
            "position": position
        }
    })
    print(shapes)
    updateCube(cubeId)


def updateCube(cubeId,rotation = None, firstFrame = False):

    global polyStuffs
    global polyData

    if firstFrame:
        polyStuffs = []
        polyData = []
    
    print(shapes.get(cubeId))
    size = shapes.get(cubeId).get("size")
    position = shapes.get(cubeId).get("position")
    color = shapes.get(cubeId).get("color")
    if rotation == None:
        rotation = shapes.get(cubeId).get("rotation")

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
    polyData.append([cubeId + "01","green"])
    polyStuffs.append((verticies[1],verticies[2],verticies[3]))
    polyData.append([cubeId + "02", "green"])
    polyStuffs.append((verticies[4],verticies[5],verticies[6]))
    polyData.append([cubeId + "03","yellow"])
    polyStuffs.append((verticies[5],verticies[6],verticies[7]))
    polyData.append([cubeId + "04", "yellow"])
    polyStuffs.append((verticies[0],verticies[1],verticies[4]))
    polyData.append([cubeId + "05","orange"])
    polyStuffs.append((verticies[4],verticies[5],verticies[1]))
    polyData.append([cubeId + "06", "orange"])
    polyStuffs.append((verticies[6],verticies[7],verticies[2]))
    polyData.append([cubeId + "07","pink"])
    polyStuffs.append((verticies[2],verticies[3],verticies[7]))
    polyData.append([cubeId + "08", "pink"])
    polyStuffs.append((verticies[0],verticies[4],verticies[6]))
    polyData.append([cubeId + "09","lime"])
    polyStuffs.append((verticies[0],verticies[2],verticies[6]))
    polyData.append([cubeId + "10", "lime"])
    polyStuffs.append((verticies[1],verticies[5],verticies[7]))
    polyData.append([cubeId + "11","white"])
    polyStuffs.append((verticies[3],verticies[1],verticies[7]))
    polyData.append([cubeId + "12", "white"])
    
    

    cubeBackend.polygons = polyStuffs
    cubeBackend.polyInfo = polyData
    print(polyData)


