"""Traffic-light controller on the Raspberry Pi 4 (GPIO + MQTT).

Normal cycle for the three lanes: yellow 3 s, then green k = 7 s per lane.
Every second it publishes the light state on `SMtraffic`, e.g. "RGR5" =
lane 1 red, lane 2 green, lane 3 red, 5 s left.
When detection.py publishes a camera index on `SMdetection`, the matching lane
gets green for 10 s, then the normal cycle resumes.

Smart Traffic PFE 2024 - Med Aziz Turki & Amen Allah Bayoudh.
"""
from time import sleep
from gpiozero import LED
import paho.mqtt.client as mqtt
import random
import threading

D=False

led11 = LED(22)#vert_voie 1
led12 = LED(17)#rouge_voie 1
led13 = LED(27)#orange_voie 1

led21 = LED(23)#vert_voie 2
led22 = LED(25)#rouge_voie 2
led23 = LED(24)#orange_voie 2

led31 = LED(5)#vert_voie 3
led32 = LED(26)#rouge_voie 3
led33 = LED(6)#orange_voie 3

led11.on()
led12.off()
led13.off()

led21.off()
led22.on()
led23.off()

led31.off()
led32.on()
led33.off()

k=7
#BCD1.off()
#BCD2.off()
#BCD3.off()

#for x in range(4):
#    BCDs[x].off()

def on_message(Client, userdata, message):
    global D
    D=True
    if message.payload.decode("utf-8") == "0":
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

    elif message.payload.decode("utf-8") == "2":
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
    elif message.payload.decode("utf-8") == "4":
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
    D=False
    
def main_prosess():
    global D
    i=0
    #_________________________________________________________________________________LOOP___________________________________________________________________________________
    while (True):
    

        if(D):
            sleep(10)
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
            if(D):
                sleep(10)
            client.publish("SMtraffic", "R"+"Y"+"R"+ str(x))
    #        convertBCD(x)
            sleep(1)
            

        if(D):
            sleep(10)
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
            if(D):
                sleep(10)
            client.publish("SMtraffic", "R"+"G"+"R"+ str(x))
    #        convertBCD(x)
            sleep(1)
            

    #3 _________________________________________________________________________orange fel voi 3____________________________________________________________________________
            
       # i=imgdetect3()
        if(D):
            sleep(10)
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
            if(D):
                sleep(10)
            client.publish("SMtraffic", "R"+"R"+"Y"+ str(x))
    #        convertBCD(x)
            sleep(1)
            
        if(D):
            sleep(10)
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
            if(D):
                sleep(10)
            client.publish("SMtraffic", "R"+"R"+"G"+ str(x))
    #        convertBCD(x)
            sleep(1)
            
        if(D):
            sleep(10)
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
            if(D):
                sleep(10)
            client.publish("SMtraffic", "Y"+"R"+"R"+ str(x))
    #        convertBCD(x)
            sleep(1)
        if(D):
            sleep(10)    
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
            if(D):
                sleep(10)
            client.publish("SMtraffic", "G"+"R"+"R"+ str(x))
    #        convertBCD(x)
            sleep(1)


client_id = "Traffic" + str(random.randint(0, 1000)) # generate client ID with pub prefix randomly
client = mqtt.Client(client_id)
client.on_message=on_message
client.connect("broker.hivemq.com",1883)
client.subscribe("SMdetection",0)
threading.Thread(target=client.loop_forever).start()
main_prosess()
