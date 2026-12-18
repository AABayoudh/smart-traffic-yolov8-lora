
//by Med Aziz Turki and Amen Allah Bayoudh L3SEM 

#include <ESP8266WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>

DHT dht(D5,DHT11);
char x[8];
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* mqtt_server = "BROKER_IP";

WiFiClient espClient;
PubSubClient BrokerClient(espClient);


//###############################################################
void setup_wifi() {
  delay(10);
  Serial.println();
  Serial.print("Connecting to internet via WiFi...");
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) 
  {
    delay(500);
    Serial.print(".");
  }
  Serial.println("");
  Serial.println("WiFi connected. IP address: ");
  Serial.println(WiFi.localIP());
}
//###############################################################
void reconnect() 
{
  while (!BrokerClient.connected()) 
  {
    if (BrokerClient.connect("esp32_000002020","pass","word")) 
    {
      Serial.println("connected to MQTT Broker.");
    } 
    else 
    {
      Serial.println("failed to connected to MQTT Broker, trying...");
      delay(2000);
    }
  }
}
//###############################################################
void setup() 
{
  Serial.begin(9600);
  dht.begin();
  setup_wifi();
  BrokerClient.setServer(mqtt_server,1883);
}

//###############################################################
void loop() {
  if (!BrokerClient.connected())
    reconnect();
  BrokerClient.loop();

//  BrokerClient.publish("test/numberone", dtostrf(dht.readTemperature(),1,2,x) );
  BrokerClient.publish("test/numberone", dtostrf(random(100),1,2,x) );

  delay(5000);
}
//###############################################################
