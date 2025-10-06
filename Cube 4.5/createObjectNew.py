import numpy as np
import math
import os
import json
import cubeBackend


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

def createCubeVerts(size,rotX,rotY,rotZ,position):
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
                        vert,rotX,"x"
                    ),rotY,"y"
                ),rotZ,"z"
            ),position
        ).tolist()
        
        vCount += 1
    return verticies

filename = "good god another cube\Cube 4.5\polygons.json"
def createCube(id,size,rotX,rotY,rotZ,position,topText,bottomText,sideText,materials):
    verts = createCubeVerts(size,rotX,rotY,rotZ,position)

    with open(filename, 'r+') as polybegones:
        polygowns = json.load(polybegones)
        polygowns[id+"_01"]= {
            "verts":[
                verts[0],
                verts[1],
                verts[2]
            ],
            "texture":sideText,
            "textVets":[
                [0,1],
                [1,1],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_02"]= {
            "verts":[
                verts[1],
                verts[2],
                verts[3]
            ],
            "texture":sideText,
            "textVets":[
                [1,1],
                [1,0],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_03"]= {
            "verts":[
                verts[1],
                verts[3],
                verts[5]
            ],
            "texture":sideText,
            "textVets":[
                [0,1],
                [1,1],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_04"] = {
            "verts":[
                verts[3],
                verts[5],
                verts[7]
            ],
            "texture":sideText,
            "textVets":[
                [1,1],
                [1,0],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_05"]= {
            "verts":[
                verts[4],
                verts[6],
                verts[0]
            ],
            "texture":sideText,
            "textVets":[
                [0,1],
                [1,1],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_06"] = {
            "verts":[
                verts[0],
                verts[2],
                verts[6]
            ],
            "texture":sideText,
            "textVets":[
                [1,1],
                [1,0],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_07"]= {
            "verts":[
                verts[5],
                verts[4],
                verts[7]
            ],
            "texture":sideText,
            "textVets":[
                [0,1],
                [1,1],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_08"] = {
            "verts":[
                verts[4],
                verts[6],
                verts[7]
            ],
            "texture":sideText,
            "textVets":[
                [1,1],
                [1,0],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_09"]= {
            "verts":[
                verts[5],
                verts[4],
                verts[0]
            ],
            "texture":topText,
            "textVets":[
                [0,1],
                [1,1],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_10"] = {
            "verts":[
                verts[0],
                verts[1],
                verts[5]
            ],
            "texture":topText,
            "textVets":[
                [1,1],
                [1,0],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_11"]= {
            "verts":[
                verts[2],
                verts[3],
                verts[6]
            ],
            "texture":bottomText,
            "textVets":[
                [0,1],
                [1,1],
                [0,0]
            ],
            "materials":materials
        }

        polygowns[id+"_12"] = {
            "verts":[
                verts[6],
                verts[7],
                verts[3]
            ],
            "texture":bottomText,
            "textVets":[
                [1,1],
                [1,0],
                [0,0]
            ],
            "materials":materials
        }
    os.remove(filename)

    with open(filename, 'w') as f:
        json.dump(polygowns, f, indent=4)

createCube(
    "pikmin",
    15,
    0,
    0,
    0,
    (0,0,0),
    'good god another cube/bricks.png',
    'good god another cube/bricks.png',
    'good god another cube/bricks.png',
    .2
)

