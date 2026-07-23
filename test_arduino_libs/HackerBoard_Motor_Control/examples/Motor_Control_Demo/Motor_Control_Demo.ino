// HackerBoard Motor Control Example
#include <HackerBoard_Motor_Control.h>

HackerBoard_Motor_Control escMotor(9);

void setup() {
  Serial.begin(115200);
  escMotor.begin();
}

void loop() {
  escMotor.setMotorSpeed(1200);
  delay(1000);
}
