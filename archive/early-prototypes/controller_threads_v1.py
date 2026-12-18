# First controller: one thread per camera + SIGUSR1 to preempt the cycle.
# Also contains the abandoned YOLOv4 vehicle-counting idea (green time = 2*count + 7 s).
# Replaced by detection.py (multiprocessing) + traffic_controller.py (MQTT).

import os
import signal
import threading
from time import sleep
from gpiozero import LED
import cv2
import numpy as np
from ultralytics import YOLO
import paho.mqtt.client as mqtt
import random


global conditiontriggered
conditiontriggered=0


class VehicleDetector:

    def __init__(self):
        # Load model 7athar
        net = cv2.dnn.readNet("dnn_model/yolov4.weights", "dnn_model/yolov4.cfg")
        self.model = cv2.dnn_DetectionModel(net)
        self.model.setInputParams(size=(832, 832), scale=1 / 255)


        # ______________________________________________________________meya9ra mel class ken lcrahab__________________________________________________________________
        self.classes_allowed = [2, 3, 5, 6, 7]


    def detect_vehicles(self, img):
        # Detect Objects
        vehicles_boxes = []
        class_ids, scores, boxes = self.model.detect(img, nmsThreshold=0.4)
        for class_id, score, box in zip(class_ids, scores, boxes):
            if score < 0.5:
                # _____________________________________________________Skip detection with low confidence______________________________________________________________
                continue

            if class_id in self.classes_allowed:
                vehicles_boxes.append(box)

        return vehicles_boxes
t=0    
k=7
vd=VehicleDetector()

#____________________________________________________________________________camera init_______________________________________________________________________________



#___________________functionnet yetlhew bkol camera wa7adha kife te5ou capture w te7seb 3dad lcrahab baad treturnih w tfs5 etaswira eli 5thetha________________________ 
def imgdetect1():
    ret, frame = camera1.read()
    cv2.imwrite("pic.jpg",frame)
    camera2.release()
    img=cv2.imread("pic.jpg")
    crop_img = img[:, :]#ROI
    vehicle_boxes=vd.detect_vehicles(crop_img)
    os.remove("pic.jpg")
    return len(vehicle_boxes)
def imgdetect2():
    ret, frame = camera2.read()
    cv2.imwrite("pic.jpg",frame)
    camera2.release()
    img=cv2.imread("pic.jpg")
    crop_img = img[:, :]#ROI
    vehicle_boxes=vd.detect_vehicles(crop_img)
    os.remove("pic.jpg")
    return len(vehicle_boxes)
def imgdetect3():
    ret, frame = camera3.read()
    cv2.imwrite("pic.jpg",frame)
    camera3.release()
    img=cv2.imread("pic.jpg")
    crop_img = img[:, :]#ROI
    vehicle_boxes=vd.detect_vehicles(crop_img)
    os.remove("pic.jpg")
    return len(vehicle_boxes)

#________________________________just fonction bech njmou nebaathou lvaleur men decimale el 4bit binare w net7akmou fel afficheur 7seg bcd______________________________
#def convertBCD(t):    
#    binary_str = bin(t)[2:].zfill(4)  # Convert to binary string
#    binary_array = [int(bit) for bit in binary_str]  # Convert each character to integer
#    for i, bit in enumerate(binary_array):
#        if bit == 1:
#            BCDs[i].on()  
#        else:
#            BCDs[i].off() 

#___________________________________________________________________________3ibara void setup____________________________________________________________________________
led11 = LED(22)#vert_voie 1
led12 = LED(17)#rouge_voie 1
led13 = LED(27)#orange_voie 1

led21 = LED(23)#vert_voie 2
led22 = LED(25)#rouge_voie 2
led23 = LED(24)#orange_voie 2

led31 = LED(5)#vert_voie 3
led32 = LED(26)#rouge_voie 3
led33 = LED(6)#orange_voie 3

#BCD1 = LED(4)
#BCD2 = LED(26)
#BCD3 = LED(12)

#BCD_pins = [5, 6, 13, 19]
#BCDs = [LED(pin) for pin in BCD_pins]


#________________________________________________________________________________inital__________________________________________________________________________________
led11.on()
led12.off()
led13.off()

led21.off()
led22.on()
led23.off()

led31.off()
led32.on()
led33.off()

#BCD1.off()
#BCD2.off()
#BCD3.off()

#for x in range(4):
#    BCDs[x].off()


def main_prosess():
    i=0
    #_________________________________________________________________________________LOOP___________________________________________________________________________________
    while (True):
    


    #1 ________________________________________________________________________orange fel voie 2_____________________________________________________________________________
       # i=imgdetect2()
        led11.off()
        led12.on()
        led13.off()

        led21.off()
        led22.off()
        led23.on()

        led31.off()
        led32.on()
        led33.off()
    #    BCD1.off()
    #    BCD2.on()
    #    BCD3.off()
        for x in range(3,0,-1):
            client.publish("SMtraffic", "R"+"Y"+"R"+ str(x))
    #        convertBCD(x)
            sleep(1)
            


    #2 __________________________________________________________________________vert fel voie 2____________________________________________________________________________
        j=2*i+k
        led11.off()
        led12.on()
        led13.off()

        led21.on()
        led22.off()
        led23.off()
        
        led31.off()
        led32.on()
        led33.off()
    #    BCD1.off()
    #    BCD2.on()
    #    BCD3.on()
        for x in range(j,0,-1):
            client.publish("SMtraffic", "R"+"G"+"R"+ str(x))
    #        convertBCD(x)
            sleep(1)
            

    #3 _________________________________________________________________________orange fel voi 3____________________________________________________________________________
            
       # i=imgdetect3()
        led11.off()
        led12.on()
        led13.off()

        led21.off()
        led22.on()
        led23.off()

        led31.off()
        led32.off()
        led33.on()
    #    BCD1.off()
    #    BCD2.off()
    #    BCD3.on()
        for x in range(3,0,-1):
            client.publish("SMtraffic", "R"+"R"+"Y"+ str(x))
    #        convertBCD(x)
            sleep(1)
            

    #4 __________________________________________________________________________vert fel voi 3_____________________________________________________________________________
        j=2*i+k
        led11.off()
        led12.on()
        led13.off()

        led21.off()
        led22.on()
        led23.off()

        led31.on()
        led32.off()
        led33.off()
    #    BCD1.on()
    #    BCD2.off()
    #    BCD3.on()
        for x in range(j,0,-1):
            client.publish("SMtraffic", "R"+"R"+"G"+ str(x))
    #        convertBCD(x)
            sleep(1)
            

    #5 _________________________________________________________________________orange fel voi 1____________________________________________________________________________
       # i=imgdetect1()
        led11.off()
        led12.off()
        led13.on()

        led21.off()
        led22.on()
        led23.off()

        led31.off()
        led32.on()
        led33.off()
        
    #    BCD1.on()
    #    BCD2.off()
    #    BCD3.off()
        for x in range(3,0,-1):
            client.publish("SMtraffic", "Y"+"R"+"R"+ str(x))
    #        convertBCD(x)
            sleep(1)
            
    #6 __________________________________________________________________________vet fel voie 1______________________________________________________________________________
        j=2*i+k
        led11.on()
        led12.off()
        led13.off()
        
        led21.off()
        led22.on()
        led23.off()

        led31.off()
        led32.on()
        led33.off()
    #    BCD1.on()
    #    BCD2.on()
    #    BCD3.off()  
        for x in range(j,0,-1):
            client.publish("SMtraffic", "G"+"R"+"R"+ str(x))
    #        convertBCD(x)
            sleep(1)

def Prosess1():
    model1 = YOLO('/home/pi/Desktop/pfe/TRAFFIC/runs/detect/train/weights/last.pt')  # load a custom model

# Threshold for detection
    threshold1 = 0.8
    camera1=cv2.VideoCapture(0)
    


    global conditiontriggered
    while True:
        # Capture frame-by-frame
        ret, frame1 = camera1.read()
        cv2.imwrite("pic1.jpg",frame1)
        img1=cv2.imread("pic1.jpg")
        # Skip frames if needed

        # Detect objects in the frame
        results1 = model1(img1)[0]

        # conditiontriggered
        for result1 in results1.boxes.data.tolist():
            x1, y1, x2, y2, score1, class_id = result1

            if score1 > threshold1:
                conditiontriggered=1
        os.remove("pic1.jpg")        
        sleep(0.5)
def Prosess2():
    model2 = YOLO('/home/pi/Desktop/pfe/TRAFFIC/runs/detect/train/weights/last.pt')  # load a custom model

# Threshold for detection
    threshold2 = 0.8
    camera2=cv2.VideoCapture(2)


    global conditiontriggered
    while True:
        # Capture frame-by-frame
        ret, frame2 = camera2.read()
        cv2.imwrite("pic2.jpg",frame2)
        img2=cv2.imread("pic2.jpg")
        
        # Skip frames if needed


        # Detect objects in the frame
        results2 = model2(img2)[0]

        # conditiontriggered
        for result2 in results2.boxes.data.tolist():
            x1, y1, x2, y2, score2, class_id = result2

            if score2 > threshold2:
                conditiontriggered=2
        os.remove("pic2.jpg")
        sleep(0.5)
            
def Prosess3():
    model3 = YOLO('/home/pi/Desktop/pfe/TRAFFIC/runs/detect/train/weights/last.pt')  # load a custom model

# Threshold for detection
    threshold3 = 0.8
    camera3=cv2.VideoCapture(4)

    global conditiontriggered
    while True:
        # Capture frame-by-frame
        ret, frame3 = camera3.read()
        cv2.imwrite("pic3.jpg",frame3)
        img3=cv2.imread("pic3.jpg")
        
        # Skip frames if needed


        # Detect objects in the frame
        results3 = model3(img3)[0]

        # conditiontriggered
        for result3 in results3.boxes.data.tolist():
            x1, y1, x2, y2, score3, class_id = result3

            if score3 > threshold3:
                conditiontriggered=3
        os.remove("pic3.jpg")
        sleep(0.5)


                

def sigusr1_handler(signal, frame):
    global conditiontriggered
    if conditiontriggered == 1:
        led11.on()
        led12.off()
        led13.off()

        led21.off()
        led22.on()
        led23.off()

        led31.off()
        led32.on()
        led33.off()
        client.publish("SMtraffic", "G"+"R"+"R")

    elif conditiontriggered == 2:
        led11.off()
        led12.on()
        led13.off()

        led21.on()
        led22.off()
        led23.off()

        led31.off()
        led32.on()
        led33.off()
        client.publish("SMtraffic", "R"+"G"+"R")
    elif conditiontriggered == 3:
        led11.off()
        led12.on()
        led13.off()

        led21.off()
        led22.on()
        led23.off()

        led31.on()
        led32.off()
        led33.off()
        client.publish("SMtraffic", "R"+"R"+"G")
    sleep(10)
    conditiontriggered=0

#condition triggered
signal.signal(signal.SIGUSR1, sigusr1_handler)    

def IFConditionTriggeredIsNot0():
    global conditiontriggered
    while True:
        if conditiontriggered != 0:
            os.kill(os.getpid(), signal.SIGUSR1)
 

client_id = "Traffic" + str(random.randint(0, 1000)) # generate client ID with pub prefix randomly
client = mqtt.Client(client_id)
client.connect("broker.hivemq.com",1883)

# multiprocess

threading.Thread(target=Prosess1).start()
threading.Thread(target=Prosess2).start()
threading.Thread(target=Prosess3).start()

threading.Thread(target=IFConditionTriggeredIsNot0).start()

while True:
    main_prosess()