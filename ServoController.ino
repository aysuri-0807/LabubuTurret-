#include <Servo.h> 

Servo X;   // Servo object for X-axis (attached to pin 9)
Servo Y;   // Servo object for Y-axis (attached to pin 3)

String inputString = "";  // buffer to store incoming serial data

void setup() {
  Serial.begin(9600);   // start serial communication at 9600 baud
  X.attach(9);          // attach X servo to digital pin 9
  Y.attach(3);          // attach Y servo to digital pin 3
}

void loop() {
  if (Serial.available() > 0) {
    // read a line of serial data until newline '\n'
    inputString = Serial.readStringUntil('\n');  

    // find the index of the comma
    int commaIdx = inputString.indexOf(',');

    // split into two parts: before and after the comma
    String XStr = inputString.substring(0, commaIdx);
    String YStr = inputString.substring(commaIdx + 1);

    // convert strings to integers
    int XVal = XStr.toInt();
    int YVal = YStr.toInt();

    // move servos to the received positions (0–180 degrees)
    X.write(XVal);
    Y.write(YVal);
  }
}
