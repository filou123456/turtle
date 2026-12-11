#Laboratoire 1
#Fait par : Maxime Tremblay Félix-Antoine Montreuil
#1 septembre 2026
#Initialisation du robot et contrôle de celui-ci
from ev_app import *
from param import *
import threading
from moteur import Moteur
from robot import Robot
import time
from datetime import datetime
import math
import cv2
from ev_app_client_api import gen_ev_externe
from param import *
from GPS import GPS
from camera import Camera
from lidar import Lidar
import ydlidar
from projecteur import Projecteur
from imu import IMU
LIDAR_TYPE = ydlidar.TYPE_TRIANGLE

class CtrlRobot(EvApp):
    moteurGauche = Moteur(6,5,13)
    moteurDroite = Moteur(15,14,18)
    vitesse = VITESSEINITIAL
    camera = Camera(640,480)
    robot = Robot(moteurGauche, moteurDroite,VITESSEINITIAL) #Envoie la vitesse initital
    gps = GPS()
    pos = gps.getPos()
    lidar = Lidar(PORT, BAUD, LIDAR_TYPE, SAMPLE_RATE, SCAN_FREQ, SINGLE_CHANNEL)
    lidar.demarrer_scan()
    TMO = CHECKTIME
    projecteur = Projecteur()
    etapeComplete = 0
    imu = IMU()



    def __init__(self, port_no):
        super().__init__(port_no, tmo=CtrlRobot.TMO)
        
        self.dernier_echantillonage = time.monotonic()

    def dispatch_event(self, ev):
        # Ici on traite les messages reçus
            currentTime = time.monotonic() # current time on the counter
            dt = currentTime - self.dernier_echantillonage 
            print(f"message recu: {ev}")

            if (ev.type != 0 and ev.type != MSG_INIT):
                donnee = ev.split()
                vitesse = float(donnee[0])

            if ev.type == MSG_AVANCER:
                print(f"avancer robot :")

                self.robot.avancer(vitesse)
                     

            elif ev.type == MSG_RECULER:

                print(f"Reculer")
                self.robot.reculer(vitesse)
                

            elif ev.type == MSG_PIVOTER_G:
                print(f"pivot g robot :")
                self.robot.tourner_gauche(vitesse)
                

            elif ev.type == MSG_PIVOTER_D:
                print(f"pivot d robot :")
                self.robot.tourner_droite(vitesse)
              

            elif ev.type == MSG_ARRETER:
                print(f"arret robot :")
                self.robot.arreter()
                                  

            elif ev.type == MSG_QUITTER:
                print("quitter")
                self.quitter()
                self.camera.arreter()
            elif ev.type == MSG_INIT:
                self.robot.arreter()  
            if dt >= self.TMO:
    
                if (self.doitArreter()):
                    self.robot.arreter()
                    print("arret")
                else:
                    self.pos = self.gps.getPos()
                    nextPos = POS_PARCOURS[self.etapeComplete]
                    angleNextPos = math.degrees(math.atan2(nextPos[1] - self.pos[1], nextPos[0] - self.pos[0])) % 360#Trouver l'angle que le robot devrait être positionné pour aller au prochain point
                    print(f"Pos {self.pos}")
                    print(f"next Pos {nextPos}")
                    print(f"angleNextPos {angleNextPos}")
                    while abs((self.imu.obtenir_cap_magnetique() - angleNextPos + 180) % 360 - 180) > MARGE_ANGLE:
                        self.robot.tourner_gauche(0.70)
                        print(f"angle du cap : {abs(self.imu.obtenir_cap_magnetique())}")
                        print(f"différence : {abs((self.imu.obtenir_cap_magnetique() - angleNextPos + 180) % 360 - 180)}")
                       
                    
                    while (abs(self.pos[0] - nextPos[0]) >= MARGE_POS or abs(self.pos[1] - nextPos[1]) >= MARGE_POS):
                        self.pos = self.gps.getPos()
                        print(f"Avancer : {self.pos}")
                        if (self.doitArreter()):
                            self.robot.arreter()
                        else:
                            self.robot.avancer(VITESSEINITIAL)
                            print("avancer")

                    
                    self.etapeComplete += 1
                    if (self.etapeComplete == 4):
                        self.quitter()
    def doitArreter(self):
    
        tabVecteur = self.lidar.lire_donnees()
        return self.projecteur.projeter(tabVecteur)
            
                    
                    
                
                    
                    
  
            
    def quitter(self):
        # Ici on fait du ménage avant de quitter
        # si nécessaire
        print("Bye bye")
        self.robot.arreter()
        
ctrl_robot = CtrlRobot(port_no=APP_CTRL_ROBOT)
ctrl_robot.run()