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
    angle1xy = math.cosh(vect1[0])
    if vect1[1] < 0:
        angle1xy = 2*pi-angle1xy
    
    angle1yz = math.cosh(vect1[1])
    if vect1[2] < 0:
        angle1yz = 2*pi-angle1xy

    norm1xy = math.cosh(tNorm[0])
    norm1yz = math.sinh(tNorm[2])

    newAnglexy = norm1xy+(norm1xy-angle1xy)
    newAnglezy = norm1yz+(norm1yz-angle1yz)

    return [math.cos(newAnglexy),math.sin(newAnglexy),math.sin(newAnglezy)]

def shadeNlight(sPointFirst,angleEntry,addedDist = 0):
    #sPoint = [dist,polyInfo,normal,pointQ]
    tColorHue = [[(0,0,0), 0]]
    tBrightness = 1
    tReflections = []
    for light in lightSources:

        perfDir = normalize(np.subtract(light[0],sPointFirst[3]).tolist())
        print("perf dir bullshit")
        print(perfDir)
        print(sPointFirst[3])
        closePerc = (light[2]-(perfDir[0] + addedDist))/light[2]
        perfDir = perfDir[1]
        #clac distance to make things quic
        if closePerc > 0:
            perfRay = castRay(sPointFirst[3],perfDir,light[2])
            inRange = True
        else:
            perfRay = None
            inRange = False

        #start of light calcs
        if perfRay == None and inRange:
            compNorms = abs(np.dot(perfDir,sPointFirst[2]))
            tBrightness += (1-tBrightness)*(.7*closePerc + .3 * compNorms)
            tColorHue.append([light[1],
                              (.5*compNorms + .5*closePerc) * tBrightness * sPointFirst[1][3]
            ])
            tReflections.append([])
        elif inRange:
            damp = sPointFirst[1][3]
            newAng = np.multiply(angleEntry,-1).tolist()

            newAng = reflectVect(newAng,perfRay[2])
            
            collison = perfRay
            tReflections.append([damp,newAng,collison])
    return [tColorHue,tBrightness,tReflections]


def castRay(Origin = (0,0,2), dir = (0,0,-1), longestDist = 500):

    localID = 0

    confirmedDot = [longestDist]

    for ABC in polygons:

        A = ABC[0]

        B = ABC[1]

        C = ABC[2]

        normal = calculateNormal(A,B,C)

        d = np.dot(normal,A)

        rayDist = findIntersect(normal,d, dir, Origin)

        if rayDist > 0.1 and rayDist < confirmedDot[0]:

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
        print(Origin)
        print(dir)
        return None


def renderPixel(origin = (0,0,2), dir = (0,0,-1)):

    rayPoint = castRay(origin, dir)

    origRay = rayPoint

    if rayPoint == None:
        return ["None","0",(0,0,255)]
    
    
    pixelcolor = shadeNlight(rayPoint, dir)
    color = rayPoint[1][2]
    colorHue = []
    for colon in pixelcolor[0]:
        colorHue.append(colon)
    brightness = pixelcolor[1]
    reflections = pixelcolor[2]

    if len(reflections) == 1:
        reflections = reflections[0]

    dampness = 1

    DistTrav = 0

    while reflections != [] and rayPoint != None:
        

        dampness *= reflections[0]

        aOE = reflections[1]
        print("ree")
        print(aOE)
        print(reflections[2][3])
        
        rayPoint = castRay(reflections[2][3], aOE)
        if rayPoint != None:
            pixelcolor = shadeNlight(rayPoint,aOE)
            DistTrav += rayPoint[0]
            for colon in pixelcolor[0]:
                colorHue.append([colon[0],colon[1]*dampness])
            brightness += (1-brightness) * pixelcolor[1] * dampness
            reflections = pixelcolor[2][0]
    
    for colhoe in colorHue:
        color = np.add(
            np.multiply(color,1-(colhoe[1]*origRay[1][3])), np.multiply(colhoe[0],(colhoe[1]*origRay[1][3]))
        )

    color = np.multiply(color,brightness).tolist()

    color= (
        int(color[0]),
        int(color[1]),
        int(color[2])
    )

    return color
