import math
import numpy as np
import random as rand
from numba import njit

pi = math.pi

polyInfo = [
    
]

polygons = [
        
]

lightSources = [

]


def calculateNormal(vectA,vectB,vectC):
    vA = np.subtract(vectB,vectA)
    vB = np.subtract(vectC,vectA)

    vNorm = np.cross(vA,vB).tolist()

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
        (triCord - np.dot(rayOrig,normalTemp))/np.dot(np.array(normalTemp),direction)
    )
    return _t

def transferData(data1,data2):
    polygons = data1
    polyInfo = data2

def shootRay(t, direction, rayOrig):
       
    return np.add(
        rayOrig, np.multiply(t,direction)
                  ).tolist()

def normalize(vTN):
    nDist = 0
    for digit in vTN:
        nDist += pow(digit,2)
    nDist = math.sqrt(nDist)
    vCount = 0
    for digit in vTN:
        vTN[vCount] = vTN[vCount]/nDist
        vCount += 1
    return [nDist,vTN]

def reflectVect(vect1, tNorm):
    vect1 = np.multiply(vect1,-1).tolist()
    
    angle1xy = math.acos(vect1[0])
    
    if vect1[1] < 0:
        angle1xy = -angle1xy
       
    angle1yz = math.acos(vect1[1])
    if vect1[2] < 0:
        angle1yz = -angle1yz

    norm1xy = math.acos(tNorm[0])
    
    if tNorm[1] < 0:
        norm1xy = -norm1xy
       
    norm1yz = math.acos(tNorm[1])
    if tNorm[2] < 0:
        norm1yz = -norm1yz

    newAnglexy = norm1xy+(norm1xy-angle1xy)
    newAnglezy = norm1yz+(norm1yz-angle1yz)

    return [math.cos(newAnglexy),math.sin(newAnglexy),math.sin(newAnglezy)]

def shadeNlight(sPointFirst,angleEntry,addedDist = 0):
    
    #sPoint = [dist,polyInfo,normal,pointQ]
    currentPoint = sPointFirst
    giveUp = False
    intersections = []
    foundLight = False
    for light in lightSources:
        while not foundLight:
            perfDir = normalize(np.subtract(light[0],currentPoint[3]).tolist())
            distToLight = perfDir[0]
            perfDir = perfDir[1]
            perfRay = castRay(currentPoint[3],perfDir,currentPoint[1],distToLight)

            if perfRay == None:
                intersections.insert(0,
                                     [currentPoint[1][2],currentPoint[1][3],distToLight,perfDir,currentPoint[2],currentPoint[3],angleEntry]
                                     )
                foundLight = True
            elif len(intersections) < 40:
                intersections.insert(0,
                    [currentPoint[1][2],currentPoint[1][3],currentPoint[0],perfDir,currentPoint[2],currentPoint[3]]
                )
                
                newAngle = reflectVect(angleEntry, currentPoint[2])

                correction = np.dot(newAngle,currentPoint[2])
                if correction < 0:
                    currentNormal = np.multiply(currentPoint[2],-1)
                    print("fliped")
                    print(currentNormal)
                else:
                    currentNormal = currentPoint[2]
                    print("not flipped")
                    
                
                
                newAngle = normalize(
                    np.divide(
                        np.add(
                            np.multiply(newAngle,.1),
                            np.multiply(currentNormal,.9))
                        ,1).tolist())[1]
                
                currentPoint = castRay(currentPoint[3],newAngle, currentPoint[1])
                currentPoint.append(newAngle)
                angleEntry = newAngle
            else:
                foundLight = True
                giveUp = True

        #bounce = Color, absorption, distTraveled, perfectDir, nromal, point q
        incLight = light
        #incLigt = origin, color, intensity
        for bounce in intersections:
            closeness = incLight[2]/(incLight[2]+bounce[2])
            compNorm = abs(np.dot(bounce[3],bounce[4]))
            brightReflection = closeness * (.1*compNorm+.9*closeness)
            colorPerc = (.5*brightReflection+.5*compNorm)*(1-bounce[1])
            colorHue = np.add(
                np.multiply(bounce[0], 1-colorPerc),
                np.multiply(incLight[1], colorPerc)
            )
            incLight = [bounce[5],colorHue,incLight[2]*brightReflection]
    colorHue = colorHue.tolist()
    finalColor = (
        int(colorHue[0] * brightReflection),
        int(colorHue[1] * brightReflection),
        int(colorHue[2] * brightReflection)
    )
    if giveUp:
        finalColor = (0,0,0)
    return finalColor
            




    
    



def castRay(Origin = (0,0,2), dir = (0,0,-1),exceptPoly = None, longestDist = 500):
    dir = normalize(list(dir))[1]
    localID = 0

    confirmedDot = [longestDist]

    for ABC in polygons:

        A = ABC[0]

        B = ABC[1]

        C = ABC[2]

        normal = calculateNormal(A,B,C)

        d = np.dot(normal,A)

        try: 
            rayDist = findIntersect(normal,d, dir, Origin)
        except:
            rayDist = -5
        if exceptPoly == None:
            pass
        elif exceptPoly == polyInfo[localID]:
            rayDist = -1

        if rayDist > 0 and rayDist < confirmedDot[0]:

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
        return None


def renderPixel(origin = (0,0,2), dir = (0,0,-1)):

    rayPoint = castRay(origin, dir)

    origRay = rayPoint

    if rayPoint == None:
        return ["None","0",(0,0,255)]
    
       
    color = shadeNlight(rayPoint, dir)

    return color
