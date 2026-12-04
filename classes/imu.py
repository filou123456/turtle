from icm20948 import ICM20948 

import time 

import math

import numpy as np 

from param import *

from lisseur import Lisseur

class IMU:

    def __init__(self):
        self.imu = ICM20948()
        self.lisseur = Lisseur(20)
        self.min_my = 0
        self.max_my = 0
        self.min_mz = 0
        self.max_mz = 0
        self.vy_precedent = 0
        self.gx_precedent = 0
        self.ay_corr_precedent = 0
        self.vy = 0
        self.angle_rotation = 0
        self.dist_y = 0
        self.vy_precedent = 0







    def obtenir_cap_magnetique(self):

        mx, my, mz = self.imu.read_magnetometer_data()
        self.min_my = min(self.min_my,my)
        self.min_mz = min(self.min_mz,mz)
        self.max_my = max(self.max_my,my)
        self.max_mz= max(self.max_mz,mz)
        corr_my = (self.max_my + self.min_my) / 2
        corr_mz = (self.max_mz + self.min_mz) / 2
        my_corrige = my - corr_my
        mz_corrige = mz - corr_mz
        angle = np.arctan2(mz_corrige,my_corrige)
        if angle < 0 :
            angle += 2 * math.pi
        degres = math.degrees(angle)
        return degres



    def obtenir_deplacement(self,est_actif,dt):
        ax, ay, az, gx, gy, gz = self.imu.read_accelerometer_gyro_data()
        if not est_actif:
            self.ay_corr_precedent = self.lisseur.lisser(ay)
            self.vy = 0
            self.vy_precedent = 0
            self.angle_rotation = 0
            self.dist_y = 0
        else:
            ay_corr = ay - self.ay_corr_precedent
            self.vy += dt * (ay_corr + self.ay_corr_precedent) / 2 * G
            self.dist_y += dt * (self.vy + self.vy_precedent) / 2
            self.angle_rotation += dt * (gx + self.gx_precedent) / 2
            self.vy_precedent = self.vy
            self.ay_corr_precedent = ay_corr
        self.gx_precedent = gx

        return self.angle_rotation, self.dist_y