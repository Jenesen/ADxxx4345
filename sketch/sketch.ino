#include <DHT.h>

#define DHTPIN 2
#define DHTTYPE DHT11
#define HEATER_PIN 8
#define COOLER_PIN 9

DHT dht(DHTPIN, DHTTYPE);

bool heater = false;
bool cooler = false;
unsigned long lastSend = 0;

void applyState() {
  digitalWrite(HEATER_PIN, heater ? HIGH : LOW);
  digitalWrite(COOLER_PIN, cooler ? HIGH : LOW);
}

void handleCommand(String line) {
  line.trim();
  if (line == "HEATER:1") {
    heater = true;
    cooler = false;
  } else if (line == "HEATER:0") {
    heater = false;
  } else if (line == "COOLER:1") {
    cooler = true;
    heater = false;
  } else if (line == "COOLER:0") {
    cooler = false;
  }
  applyState();
}

void setup() {
  Serial.begin(9600);
  pinMode(HEATER_PIN, OUTPUT);
  pinMode(COOLER_PIN, OUTPUT);
  dht.begin();
  applyState();
}

void loop() {
  while (Serial.available() > 0) {
    String line = Serial.readStringUntil('\n');
    handleCommand(line);
  }

  if (millis() - lastSend >= 2000) {
    lastSend = millis();
    float t = dht.readTemperature();
    if (isnan(t)) {
      Serial.println("ERR:SENSOR");
    } else {
      Serial.print("TEMP:");
      Serial.print(t, 1);
      Serial.print(";HEATER:");
      Serial.print(heater ? 1 : 0);
      Serial.print(";COOLER:");
      Serial.println(cooler ? 1 : 0);
    }
  }
}