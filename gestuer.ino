#include <Servo.h>

Servo servoThumb, servoIndex, servoMiddle, servoRing, servoPinky;

void setup() {
  Serial.begin(9600);

  servoThumb.attach(12);
  servoIndex.attach(9);
  servoMiddle.attach(11);
  servoRing.attach(8);
  servoPinky.attach(10);
}

void loop() {
  static String input = "";
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '$') {
      input = ""; // Start new message
    } else if (input.length() < 5) {
      input += c;
    }

    if (input.length() == 5) {
      servoThumb.write(input[0] == '1' ? 180 : 0);
      servoIndex.write(input[1] == '1' ? 180 : 0);
      servoMiddle.write(input[2] == '1' ? 180 : 0);
      servoRing.write(input[3] == '1' ? 180 : 0);
      servoPinky.write(input[4] == '1' ? 180 : 0);
      input = "";  // Reset for next packet
    }
  }
}