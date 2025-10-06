import math
import numpy as np
import json
from PIL import Image
#import line_profiler

LINE_PROFILE=1 

pi = math.pi

polybegones = open("Cube 4.5.3\polygons.json", "r")

polygons = json.load(polybegones)

lightSources = [

]


def calculateNormal(vectA,vectB,vectC):
    vA = np.subtract(vectB,vectA)
    vB = np.subtract(vectC,vectA)

    vNorm = np.cross(vA,vB).tolist()
    
    return vNorm


def findIntersect(normalTemp,triCord, direction, rayOrig):
    intBot = np.dot(normalTemp,direction)
    
    _t = (
        (triCord-np.dot(rayOrig,normalTemp))/intBot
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

def testInterfere(rayOrig,rayEnd, ignore = None):
    rayDir = normalize(np.subtract(rayEnd,rayOrig).tolist())
    distToEnd = rayDir[0]
    rayDir = rayDir[1]
    endResult = castRay(rayOrig,rayDir,ignore,distToEnd)
    return [rayDir,distToEnd,endResult]

#@line_profiler.profile
def shadeNlight(sPointFirst,angleEntry,addedDist = 0):
    
    g = 0
    #sPoint = [dist,polyInfo,normal,pointQ]
    currentPoint = sPointFirst
    giveUp = False
    intersections = []
    foundLight = False
    for light in lightSources:
        bloioiingg = 0
        while not foundLight:
            rayTest = testInterfere(currentPoint[3],light[0],currentPoint[1][0])
            perfDir = rayTest[0]
            distToLight = rayTest[1]
            perfRay = rayTest[2]
#bounce = Color, absorption, distTraveled, perfectDir, nromal, point q
            jCount = 0
            for jangle in intersections:
                if not jCount == len(intersections)-1 and jangle[5] != currentPoint[3]:
                    directRay = testInterfere(currentPoint[3],jangle[5],currentPoint[1][0])
                    if not directRay[2] and jangle[2] > directRay [1]:
                        del intersections[jCount+1:len(intersections)]
                        jangle[2] = directRay[1]
                        jangle[3] = directRay[0]
                        intersections[jCount] = jangle
                jCount += 1

            if perfRay == None:
                intersections.insert(0,
                                     [currentPoint[1][1],currentPoint[1][2],distToLight,perfDir,currentPoint[2],currentPoint[3],angleEntry]
                                     )
                foundLight = True
            elif bloioiingg < 10:
                bloioiingg += 1
                intersections.insert(0,
                    [currentPoint[1][1],currentPoint[1][2],currentPoint[0],perfDir,currentPoint[2],currentPoint[3]]
                )
                
                newAngle = reflectVect(angleEntry, currentPoint[2])

                correction = np.dot(newAngle,currentPoint[2])
                if correction < 0:
                    currentNormal = np.multiply(currentPoint[2],-1)
                else:
                    currentNormal = currentPoint[2]
                    
                
                
                newAngle = normalize(
                    np.divide(
                        np.add(
                            np.multiply(newAngle,.04),
                            np.multiply(currentNormal,.96))
                        ,1).tolist())[1]
                
                currentPoint = castRay(currentPoint[3],newAngle, currentPoint[1][0])

                if currentPoint == None:
                    foundLight = True
                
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
            colorPerc = (.7*brightReflection+.3*compNorm)*(1-bounce[1])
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

def colorPoint(triangleVerts,baryCords,texture):

    texture = Image.open(texture)
    width, height = texture.size
    triA = [
        triangleVerts[0][0] * width,
        triangleVerts[0][1] * height
    ]
    triB = [
        triangleVerts[1][0] * width,
        triangleVerts[1][1] * height
    ]
    triC = [
        triangleVerts[2][0] * width,
        triangleVerts[2][1] * height
    ]
    cordnateX = int(triA[0]*baryCords[1] + triB[0]*baryCords[2] + triC[0]*(1-baryCords[1]-baryCords[2]))
    cordnateY = int(triA[1]*baryCords[1] + triB[1]*baryCords[2] + triC[1]*(1-baryCords[1]-baryCords[2]))
    cordnateY = cordnateY * -1 + height
    cordnateX = cordnateX * -1 + width
    rgbText = texture.convert('RGB')
    if cordnateX >= width:
        cordnateX = width
    if cordnateY >= height:
        cordnateY = height
        
    r, g, b = rgbText.getpixel((cordnateX - 1, cordnateY - 1))
    return (r, g, b)

#@line_profiler.profile
def castRay(Origin = (0,0,2), dir = (0,0,-1),exceptPoly = None, longestDist = 500):

    dir = normalize(list(dir))[1]

    localID = 0

    confirmedDot = [longestDist]

    for polyDict in polygons:

        polyInfo = polygons[polyDict]

        ABC = polyInfo['verts']

        A = ABC[0]

        B = ABC[1]

        C = ABC[2]

        normal = calculateNormal(A,B,C)

        denom = normalize(normal)

        normal = denom[1]

        denom = denom[0]

        d = np.dot(normal,A)
        
        try: 
            rayDist = findIntersect(normal,d, dir, Origin)
        except:
            rayDist = -5
        if exceptPoly == None:
            pass
        elif exceptPoly == polyDict:
            rayDist = -1

        if rayDist > 0 and rayDist < confirmedDot[0]:

            pointQ = shootRay(rayDist, dir, Origin)

            bCordA = np.dot(np.cross(np.subtract(B,A),np.subtract(pointQ,A)),normal)
            bCordB = np.dot(np.cross(np.subtract(C,B),np.subtract(pointQ,B)),normal)
            bCordC = np.dot(np.cross(np.subtract(A,C),np.subtract(pointQ,C)),normal)

            bTemp = normalize([bCordA,bCordB,bCordC])[0]

            bCordA /= bTemp
            bCordB /= denom
            bCordC /= denom
            
            if (
                bCordA >= 0 and
                bCordB >= 0 and
                bCordC >= 0
            ):
                color = colorPoint(
                    polyInfo['textVets'],
                    [bCordA,bCordB,bCordC],
                    polyInfo['texture']
                )
                
                texture = [
                    polyDict,
                    color,
                    polyInfo['materials']
                ]
                confirmedDot = [rayDist,texture,normal,pointQ]
        localID += 1

    if confirmedDot != [longestDist]:
        return confirmedDot

    else:
        return None


def renderPixel(origin = (0,0,2), dir = (0,0,-1)):

    dir = normalize(list(dir))[1]

    rayPoint = castRay(origin, dir)

    origRay = rayPoint

    if rayPoint == None:
        return [0,0,255]
    
       
    color = shadeNlight(rayPoint, dir)

    return color
