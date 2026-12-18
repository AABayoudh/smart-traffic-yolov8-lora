#include <heltec.h>
#include <WiFi.h>
#include <PubSubClient.h>

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* mqttserver = "broker.hivemq.com";

#define BAND 868E6 //frequency in Hz (433E6, 866E6, 915E6)
WiFiClient espClient;
PubSubClient BrokerClient(espClient);
String messagetraff;

void WIFISetUp(void)
{
  WiFi.disconnect(true); delay(1000);
  WiFi.mode(WIFI_STA);
  WiFi.setAutoConnect(true);
  WiFi.begin(ssid,password); delay(100);
  while(WiFi.status() != WL_CONNECTED)
    {Heltec.display -> drawString(0, 0, "Connecting...");
     Heltec.display -> display();
     delay(500);}
  if(WiFi.status() == WL_CONNECTED)
    {Heltec.display -> clear();
    Heltec.display -> drawString(0, 0, "WiFi Connected.");
    Heltec.display -> display();}}
    
void reconnect()
{
  while (!BrokerClient.connected())
{
  if (BrokerClient.connect("client_9876543210","MQTT_USER","MQTT_PASSWORD","gateway/lora",2,true,"I'm connected")){
     BrokerClient.subscribe("SMtraffic",0);}//Connected to MQTT Broker
  else
    {Heltec.display->clear();
     Heltec.display -> drawString(0, 0, "not connected");
     Heltec.display->display();
     delay(500);}}}
     
void callback (char* topic, byte* message, unsigned int length) {
  
  for (int i = 0; i < length; i++) {
    Serial.print((char) message [i]);
    messagetraff += (char) message [i]; }}
    
void setup()

{
  Heltec.begin(true /DisplayEnable/, true /LoRa/, false /Serial/, true /PABOOST Enable/, BAND /long BAND/);
  Heltec.display->init();
  
  WIFISetUp();
  BrokerClient.setServer(mqtt_server,1883);
  BrokerClient.setCallback(callback);
  Heltec.display->flipScreenVertically();
  Heltec.display->setFont(ArialMT_Plain_16);
  Heltec.display->setTextAlignment(TEXT_ALIGN_LEFT);
  delay(1000);}
  
void loop()
{
  if (!BrokerClient.connected()){
  reconnect();}
  Heltec.display->clear();
     Heltec.display -> drawString(0, 0, "__"+messagetraff.substring(3,5));
     Heltec.display->display();
  BrokerClient.loop();
  LoRa.beginPacket();
  LoRa.setTxPower(14,RF_PACONFIG_PASELECT_PABOOST);
  LoRa.print(messagetraff);
  LoRa.endPacket();
 }
