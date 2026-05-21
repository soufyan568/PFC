#include <Servo.h>

Servo ESC1; // turning left
Servo ESC2; // vertical
Servo ESC3; // turning right
Servo ESC4; // vertical

int turnValue = 90;
int verticalValue = 0;

void setup() {

  Serial.begin(9600);

  ESC1.attach(9);
  ESC2.attach(10);
  ESC3.attach(6);
  ESC4.attach(5);

  // stop states
  ESC1.write(90);
  ESC3.write(90);

  ESC2.write(0);
  ESC4.write(0);

  delay(5000);

  Serial.println("READY");
}

void loop() {

  if (Serial.available()) {

    String data = Serial.readStringUntil('\n');

    int commaIndex = data.indexOf(',');

    if (commaIndex > 0) {

      turnValue = data.substring(0, commaIndex).toInt();
      verticalValue = data.substring(commaIndex + 1).toInt();

      // safety
      turnValue = constrain(turnValue, 0, 180);
      verticalValue = constrain(verticalValue, 0, 180);

      // TURNING
      ESC1.write(turnValue);
      ESC3.write(180 - turnValue);

      // VERTICAL
      ESC2.write(verticalValue);
      ESC4.write(verticalValue);

      Serial.print(turnValue);
      Serial.print(" ");
      Serial.println(verticalValue);
    }
  }
}