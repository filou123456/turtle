from param import *

import serial

import time

class GPS :

    def __init__(self):

        self.ser = serial.Serial()
        self.ser.port = "/dev/ttyACM0"
        self.ser.baudrate = 115200
        self.ser.bytesize = serial.EIGHTBITS
        self.ser.parity = serial.PARITY_NONE
        self.ser.stopbits = serial.STOPBITS_ONE
        self.ser.timeout = 1
        self.ser.open()

        #Demarrer la communication avec la borne
        self.ser.write(b'\r\r')
        time.sleep(1)
        self.ser.write(b'lep\n')

    def getPos(self):
        self.ser.reset_input_buffer() #reset les données pour avoir la derniere données
        data = self.ser.readline().decode('utf-8').strip()  # data
        #Regarder si les 3 premières lettres sont POS, sinon on recommence
        while data[:3] != "POS":
            data = self.ser.readline().decode('utf-8').strip()  # data

        dataSplit = data.split(',')
        x = float(dataSplit[1])
        y = float(dataSplit[2])
        return (x,y)
        

    def closeGPS(self):
        self.ser.close()

