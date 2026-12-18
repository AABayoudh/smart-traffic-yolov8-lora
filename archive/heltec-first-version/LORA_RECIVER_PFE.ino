#include <heltec.h>
#include <SPI.h>
#include <MFRC522.h>

#define BAND 868E6 //frequency in Hz (433E6, 866E6, 915E6)

#define R 3
#define Y 4
#define G 5

String packet ;
String temps;



MFRC522 mfrc522(10, 9); 

void AfficheLoRaData(int packetSize){
packet ="";
for (int i = 0; i < packetSize; i++)
{ packet += (char) LoRa.read(); }
temps= packet.substring(3,5);

}


void setup() {
Heltec.begin(true /Display/, true /LoRa/, false /Serial/, true /PABOOST Enable/, BAND /long BAND/);
Heltec.display->init();

SPI.begin();      // Initiate  SPI bus
mfrc522.PCD_Init();

pinMode(R,OUTPUT);
pinMode(Y,OUTPUT);
pinMode(G,OUTPUT);

delay(1000);
LoRa.receive();
}
void loop() {



if ( ! mfrc522.PICC_IsNewCardPresent()) 
  {
    int packetSize = LoRa.parsePacket();
    if (packetSize)
      AfficheLoRaData(packetSize);
      return;
  }
  // Select one of the cards
  if ( ! mfrc522.PICC_ReadCardSerial()) 
  {
    int packetSize = LoRa.parsePacket();
    if (packetSize)
      AfficheLoRaData(packetSize);
      return;
  }
  
  //Show UID on serial monitor
  String content= "";
  //byte letter;
  for (byte i = 0; i < mfrc522.uid.size; i++) 
  {
    // Serial.print(mfrc522.uid.uidByte[i] < 0x10 ? " 0" : " ");
   //  Serial.print(mfrc522.uid.uidByte[i], HEX);
     content.concat(String(mfrc522.uid.uidByte[i] < 0x10 ? " 0" : " "));
     content.concat(String(mfrc522.uid.uidByte[i], HEX));
  }
  content.toUpperCase();
  if (content.substring(1) == "XX XX XX XX") //change here the UID of the card/cards that you want to give access
  {
    for(int i=0;i<72000;i++)
    {
      int packetSize = LoRa.parsePacket();
      if (packetSize)
      AfficheLoRaData(packetSize);
      
      if(packet.substring(0,1)=="R")
      {
        digitalWrite(R,HIGH);
        digitalWrite(Y,LOW);
        digitalWrite(G,LOW);
      }else if(packet.substring(0,1)=="Y"){
        digitalWrite(R,LOW);
        digitalWrite(Y,HIGH);
        digitalWrite(G,LOW);
      }else if(packet.substring(0,1)=="G"){
        digitalWrite(R,LOW);
        digitalWrite(Y,LOW);
        digitalWrite(G,HIGH);
      }
      Heltec.display->clear();
      Heltec.display->drawStringMaxWidth(0 , 0 , 128, "__"+temps);
      Heltec.display->display();
      
     }Heltec.display->clear();
  }else  if (content.substring(1) == "XX XX XX XX") //change here the UID of the card/cards that you want to give access
  {
    for(int i=0;i<72000;i++)
    {
      int packetSize = LoRa.parsePacket();
      if (packetSize)
      AfficheLoRaData(packetSize);
      
      if(packet.substring(1,2)=="R")
      {
        digitalWrite(R,HIGH);
        digitalWrite(Y,LOW);
        digitalWrite(G,LOW);
      }else if(packet.substring(1,2)=="Y"){       
        digitalWrite(R,LOW);
        digitalWrite(Y,HIGH);
        digitalWrite(G,LOW);
      }else if(packet.substring(1,2)=="G"){
        digitalWrite(R,LOW);
        digitalWrite(Y,LOW);
        digitalWrite(G,HIGH);
      }
      Heltec.display->clear();
      Heltec.display->drawStringMaxWidth(0 , 0 , 128, "__"+temps);
      Heltec.display->display();
      
     }Heltec.display->clear();
     
  }else  if (content.substring(1) == "XX XX XX XX") //change here the UID of the card/cards that you want to give access
  {
    for(int i=0;i<72000;i++)
    {
      int packetSize = LoRa.parsePacket();
      if (packetSize)
      AfficheLoRaData(packetSize);
      
      if(packet.substring(2,3)=="R")
      {
        digitalWrite(R,HIGH);
        digitalWrite(Y,LOW);
        digitalWrite(G,LOW);
      }else if(packet.substring(2,3)=="Y"){
        digitalWrite(R,LOW);
        digitalWrite(Y,HIGH);
        digitalWrite(G,LOW);
      }else if(packet.substring(2,3)=="G"){
        digitalWrite(R,LOW);
        digitalWrite(Y,LOW);
        digitalWrite(G,HIGH);
      }
      Heltec.display->clear();
      Heltec.display->drawStringMaxWidth(0 , 0 , 128, "__"+temps);
      Heltec.display->display();
      
     }
     Heltec.display->clear();
  }


}
