import math
from param import *
import numpy as np
import cv2
class Projecteur:
         
#recois distance et angle A
    def calculerCordPolaire(self,angle,range):
        x = -range*math.sin(angle)
        y = range*math.cos(angle)

        return (x,y)

    def mettreAEchelle(self,x,y):
        xImage = CENTRE_LARGEUR + x * ECHELLE
        yImage = CENTRE_HAUTEUR + y * ECHELLE
        return (int(xImage),int(yImage))
                     
    def projeter(self,tabVecteur):
        #image = np.zeros((TAILLE_HAUTEUR, TAILLE_LARGEUR, 3),np.uint8)
        for point in tabVecteur:

            x,y = self.calculerCordPolaire(point.angle,point.range) 
            xImage,yImage = self.mettreAEchelle(x,y)    
            if (point.range < 0.50 and point.range > 0.10 and abs(math.degrees(point.angle)) > 170):
                return True
            return False


                
        #v2.imshow("Scan robot lidar", image)
        #cv2.waitKey(1)
  
        
        
