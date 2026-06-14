#include <WiFi.h>

const int trigPin = 5;
const int echoPin = 18;

float binHeight = 30;

void setup() {
  Serial.begin(115200);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
}

float getDistance() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);

  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  long duration = pulseIn(echoPin, HIGH);
  return duration * 0.034 / 2;
}

void loop() {
  float distance = getDistance();
  float fill = (1 - distance / binHeight) * 100;

  Serial.print("Fill: ");
  Serial.println(fill);

  delay(2000);
}