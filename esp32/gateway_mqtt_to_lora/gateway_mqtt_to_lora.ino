// MQTT -> LoRa gateway (ESP32 + SX1276, 868 MHz).
// Subscribes to SMtraffic / SMdetection on HiveMQ and re-broadcasts every message over LoRa.
// Smart Traffic PFE 2024 - Med Aziz Turki & Amen Allah Bayoudh.

#include <SPI.h>
#include <LoRa.h>
#include <WiFi.h>
#include <PubSubClient.h>

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* mqttserver = "broker.hivemq.com";
WiFiClient espClient;
PubSubClient BrokerClient(espClient);
String messagetraff;

const int csPin = 18;   // LoRa radio chip select
const int resetPin = 14;  // LoRa radio reset
const int irqPin = 26;   // change for your board; LoRa radio interrupt
void WIFISetUp(void) {
  WiFi.disconnect(true);
  delay(1000);
  WiFi.mode(WIFI_STA);
  WiFi.setAutoConnect(true);
  WiFi.begin(ssid, password);
  delay(100);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }
  if (WiFi.status() == WL_CONNECTED) {
  }
}

void reconnect() {
  while (!BrokerClient.connected()) {
    if (BrokerClient.connect("client_9876543210", "MQTT_USER", "MQTT_PASSWORD", "gateway/lora", 2, true, "I'm connected")) {
      BrokerClient.subscribe("SMtraffic", 0);
      BrokerClient.subscribe("SMdetection", 0);

    } else {
      delay(500);
    }
  }
}

void callback(char* topic, byte* message, unsigned int length) {
  messagetraff = ""; // Clear previous message
  for (int i = 0; i < length; i++) {
    messagetraff += (char)message[i];
  }
  if (String(topic) == "SMdetection") {
    messagetraff = "Voie " + messagetraff +" !"; 
  }

}


void setup() {
  Serial.begin(9600);
  while (!Serial);

  Serial.println("LoRa Sender");

  // override the default CS, reset, and IRQ pins (optional)
  LoRa.setPins(csPin, resetPin, irqPin);

  if (!LoRa.begin(868E6)) { // Initialize LoRa at 868 MHz
    Serial.println("Starting LoRa failed!");
    while (1);
  }
  WIFISetUp();
  BrokerClient.setServer(mqttserver, 1883);
  BrokerClient.setCallback(callback);
  delay(1000);
}

void loop() {
    if (!BrokerClient.connected()) {
    reconnect();
  }
  BrokerClient.loop();
    if (messagetraff.length() > 0) { // Send only if there is a message
  LoRa.beginPacket();
    LoRa.print(messagetraff);
    LoRa.endPacket();

    }
}
