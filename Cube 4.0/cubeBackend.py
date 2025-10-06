import math
import numpy as np



polyInfo = [
    
]

polygons = [
        
]


def calculateNormal(vectA,vectB,vectC):
    vA = np.subtract(vectB,vectA)
    vB = np.subtract(vectC,vectA)

    vNorm = np.cross(vA,vB)

    vNorm = vNorm.tolist()

    vDist = (
        math.sqrt((
            pow(vNorm[0],2)+pow(vNorm[1],2)+pow(vNorm[2],2)
        ))
    )

    vNorm = np.divide(vNorm,vDist)

    vNorm = vNorm

    return vNorm


def findIntersect(normalTemp,triCord, direction, rayOrig):
    _t = (
        (triCord - np.dot(rayOrig,normalTemp))/np.dot(normalTemp,direction)
    )
    return _t

def transferData(data1,data2):
    polygons = data1
    polyInfo = data2

def shootRay(t, direction, rayOrig):
       
    return np.add(
        rayOrig, np.multiply(t,direction)
                  ).tolist()



def renderPixel(Origin = (0,0,2), dir = (0,0,-1)):
    Origin

    localID = 0

    confirmedDots = []

    for ABC in polygons:

        A = ABC[0]

        B = ABC[1]

        C = ABC[2]

        normal = calculateNormal(A,B,C)

        d = np.dot(normal,A)

        rayDist = findIntersect(normal,d, dir, Origin)

        pointQ = shootRay(rayDist, dir, Origin)
        
        
        if (
            np.dot(np.cross(np.subtract(B,A),np.subtract(pointQ,A)),normal) >= 0 and
            np.dot(np.cross(np.subtract(C,B),np.subtract(pointQ,B)),normal) >= 0 and
            np.dot(np.cross(np.subtract(A,C),np.subtract(pointQ,C)),normal) >= 0
        ):
            confirmedDots.append([pointQ,polyInfo[localID]])

        localID += 1
    if len(confirmedDots) > 0:
        for dotIndex in range(len(confirmedDots)):
            confirmedDots[dotIndex][0] = (
                pow(confirmedDots[dotIndex][0][0],2) +
                pow(confirmedDots[dotIndex][0][1],2) +
                pow(confirmedDots[dotIndex][0][2],2)
            )
        return sorted(confirmedDots)[0][1]
    else:
        return [None,"blue"]
    
        
    


