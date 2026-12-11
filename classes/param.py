#Params et constantes

#Paramètres image
TAILLE_LARGEUR = 480
TAILLE_HAUTEUR = 640 
ECHELLE = 100 #1m = 100 pixel
CENTRE_LARGEUR = TAILLE_LARGEUR / 2
CENTRE_HAUTEUR = TAILLE_HAUTEUR / 2

#Envoie de message
APP_CTRL_ROBOT = 8000 
APP_LIGNE = 8001
APP_PATROUILLEUR = 8002
IP = "192.168.137.32"
#Les nombres indiquent les actions qui peut être transmis vers le robot
MSG_AVANCER = 1
MSG_RECULER = 2
MSG_PIVOTER_G = 3
MSG_PIVOTER_D = 4
MSG_ARRETER = 5
MSG_ACCELERER = 6
MSG_RALENTIR = 7
MSG_QUITTER = 8
MSG_POSITION = 9
MSG_INIT = 10
MSG_SONAR = 11
MSG_IMU_INFO = 12
MSG_CAPTURER = 13   
CHANGEMENTVITESSE = 0.05 #Changement de la vitesse quand on accélère / ralentie
MAXVITESSE = 1  #Vitesse maximal
VITESSEINITIAL = 0.5 #Vitesse de départ choisit par nous

# Parametres encodeur
CIRCONFERENCE_ROUE = 21.5
TRANSITIONS_ROUE = 40


#Parametres robot
POSITION_DEPART = (0, 0) # (x, y)
L = 0.13  # distance entre les deux roues (13cm)

#Autres
VITESSE_SON = 343 #m/s

#Paramètre camra/HSV
SURFACE_MIN = 150 
SURFACE_MAX = 7000 
LARGEUR = 320
HAUTEUR = 240

#Paramètre IMU
G = 9.80665
INTERVALLE_IMU = 0.05 # 50ms 

#Paramètre Lidar
PORT = "/dev/ttyUSB0"
BAUD = 128000
SAMPLE_RATE = 8
SCAN_FREQ = 7.0
SINGLE_CHANNEL = False





#Paramètre IA
IMAGE_DIR = "C:/Users/maxim/Documents/GitHub/turtle/classes/image_rgb" 
TAILLE_LOT = 32  
TAILLE_IMG = 128
NB_CLASSES = 2
CHEMIN =  "/home/pi/classes/model/kf2_modele.pt"
CHECKTIME = 0.1

#Paramètres GPS
POS_PARCOURS = [(7.67, 10.89), (5.4, 4.1), (5.4, 6.3), (4.1, 6.1)]
MARGE_POS = 0.15
MARGE_ANGLE = 5

#Tranfer
#source ~/pyenv/bin/activate
#scp -r "C:\Users\maxim\Documents\GitHub\turtle\classes" pi@192.168.137.147:/home/pi/