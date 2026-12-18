// Test-car receiver (ESP32 + SX1276 LoRa + MFRC522 RFID + 3 LEDs).
// The RFID tag at each lane entrance tells the car which light it is facing;
// the car then mirrors that character of the LoRa message (R/Y/G) on its LEDs.
// Replace the tag UIDs below with your own cards.
// Smart Traffic PFE 2024 - Med Aziz Turki & Amen Allah Bayoudh.

#include <SPI.h>
#include <LoRa.h>
#include <MFRC522.h>

#define RST_PIN     22     // Reset pin for RC522
#define SS_PIN      21     // SDA pin for RC522
#define R 12
#define Y 13
#define G 33

String loraData = ""; // Variable to store LoRa data
String rfidData = ""; // Variable to store RFID data

MFRC522 mfrc522(SS_PIN, RST_PIN); 
const int csPin = 18;   // LoRa radio chip select
const int resetPin = 14;  // LoRa radio reset
const int irqPin = 26;   // LoRa radio interrupt


void onRecive(int packetSize){ 

  loraData = ""; 
  for (int i = 0; i < packetSize; i++){  
    loraData += (char) LoRa.read(); } 
  Serial.println(loraData);
}


void setup() {
  Serial.begin(115200);
  LoRa.setPins(csPin, resetPin, irqPin);
  if (!LoRa.begin(868E6)) { // Initialize LoRa at 868 MHz
    Serial.println("Starting LoRa failed!");
    while (1);
  }
  SPI.begin();
  mfrc522.PCD_Init();
  pinMode(R, OUTPUT);
  pinMode(Y, OUTPUT);
  pinMode(G, OUTPUT);
  Serial.println("LoRa initialization successful");
  
  delay(500);
}

void loop() {
  int packetSize = LoRa.parsePacket(); 
  if (packetSize)  
    onRecive(packetSize); 
    
  if (mfrc522.PICC_IsNewCardPresent()){
    Serial.println("ok");
  if (mfrc522.PICC_ReadCardSerial()) {
  rfidData = "";
  for (byte i = 0; i < mfrc522.uid.size; i++) 
  {
     rfidData.concat(String(mfrc522.uid.uidByte[i] < 0x10 ? " 0" : " "));
     rfidData.concat(String(mfrc522.uid.uidByte[i], HEX));
  }
  rfidData.toUpperCase();
  Serial.println(rfidData);
  mfrc522.PICC_HaltA();
  mfrc522.PCD_StopCrypto1();
  }}

   if (rfidData.substring(1) == "0B D9 0B 1C") {
      // Turn off the lights and clear the display
      digitalWrite(R, LOW);
      digitalWrite(Y, LOW);
      digitalWrite(G, LOW);
    }


  if (rfidData.substring(1) == "13 9A 7A 0C") {    
    if (loraData.substring(0, 1) == "R") {
      digitalWrite(R, HIGH);
      digitalWrite(Y, LOW);
      digitalWrite(G, LOW);
    } else if (loraData.substring(0, 1) == "Y") {
      digitalWrite(R, LOW);
      digitalWrite(Y, HIGH);
      digitalWrite(G, LOW);
    } else if (loraData.substring(0, 1) == "G") {
      digitalWrite(R, LOW);
      digitalWrite(Y, LOW);
      digitalWrite(G, HIGH);
    }
  } else if (rfidData.substring(1) == "93 76 09 35") {
    if (loraData.substring(1, 2) == "R") {
      digitalWrite(R, HIGH);
      digitalWrite(Y, LOW);
      digitalWrite(G, LOW);
    } else if (loraData.substring(1, 2) == "Y") {       
      digitalWrite(R, LOW);
      digitalWrite(Y, HIGH);
      digitalWrite(G, LOW);
    } else if (loraData.substring(1, 2) == "G") {
      digitalWrite(R, LOW);
      digitalWrite(Y, LOW);
      digitalWrite(G, HIGH);
    }
  } else if (rfidData.substring(1) == "A3 A2 C2 36") {
    if (loraData.substring(2, 3) == "R") {
      digitalWrite(R, HIGH);
      digitalWrite(Y, LOW);
      digitalWrite(G, LOW);
    } else if (loraData.substring(2, 3) == "Y") {
      digitalWrite(R, LOW);
      digitalWrite(Y, HIGH);
      digitalWrite(G, LOW);
    } else if (loraData.substring(2, 3) == "G") {
      digitalWrite(R, LOW);
      digitalWrite(Y, LOW);
      digitalWrite(G, HIGH);
    }
  }
}
