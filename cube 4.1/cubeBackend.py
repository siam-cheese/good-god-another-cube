import math
import numpy as np



polyInfo = [
    
]

polygons = [
        
]

lightSources = [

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

def shadeNlight(sPointFirst):
    #Starting point (distFrom Camera, Poly Information, Poly Normal, 3D intersection point)
    #lightSources (origin, color, intensity)
    sDist_cam = sPointFirst[0]
    sInfo = sPointFirst[1]
    #sInfo = (Obj ID, poly ID, color, absorption)
    sNorm = sPointFirst[2]
    sPoint = sPointFirst[3]
    sColor = sInfo[2]
    brightPercent = 0
    blendpercent = 0

    for light in lightSources:

        perfectVect = np.subtract(light[0],sPoint)
        
        perfList = perfectVect.tolist()

        sDist_light = (
            math.sqrt((
                pow(perfList[0],2)+pow(perfList[1],2)+pow(perfList[2],2)
            )))
        
        compNorm = abs(np.dot(np.divide(perfectVect,sDist_light),sNorm))

        tempInt = 1-(sDist_light/light[2])

        
        intensity = (3*tempInt+compNorm)/4

        brightPercent += ((1-brightPercent)*intensity)

        blendPercent = np.multiply(
            np.multiply(compNorm,intensity),
            1-sInfo[3][0]
            )

        sColor = np.add(
            np.multiply(blendPercent, light[1]),
            np.multiply(1-blendPercent, sColor)
        )

    sColor = np.multiply(sColor,brightPercent).tolist()
    sColor = (
        int(sColor[0]),
        int(sColor[1]),
        int(sColor[2])
    )

    sInfo2 = [sInfo[0],sInfo[1],sColor]
    sPointFirst[1] = sInfo2
    
    return sPointFirst



def castRay(Origin = (0,0,2), dir = (0,0,-1)):

    longestDist = 500

    localID = 0

    confirmedDot = [longestDist]

    for ABC in polygons:

        A = ABC[0]

        B = ABC[1]

        C = ABC[2]

        normal = calculateNormal(A,B,C)

        d = np.dot(normal,A)

        rayDist = findIntersect(normal,d, dir, Origin)

        if rayDist >= 0 and rayDist < confirmedDot[0]:

            pointQ = shootRay(rayDist, dir, Origin)
            
            
            if (
                np.dot(np.cross(np.subtract(B,A),np.subtract(pointQ,A)),normal) >= 0 and
                np.dot(np.cross(np.subtract(C,B),np.subtract(pointQ,B)),normal) >= 0 and
                np.dot(np.cross(np.subtract(A,C),np.subtract(pointQ,C)),normal) >= 0
            ):
                if len(confirmedDot) == 0 or confirmedDot[0] > rayDist:
                    confirmedDot = [rayDist,polyInfo[localID],normal,pointQ]
        localID += 1

    if confirmedDot != [longestDist]:
        return confirmedDot

    else:
        return ["None","0",(0,0,255)]


def renderPixel(origin = (0,0,2), dir = (0,0,-1)):

    rayPoint = castRay(origin, dir)

    if rayPoint == ["None","0",(0,0,255)]:
        return rayPoint
    
    pixelcolor = shadeNlight(rayPoint)[1]

    return pixelcolor
