// HackerBoard Sensors Example
#include <HackerBoard_Sensors.h>

HackerBoard_Sensors imu;

void setup() {
  Serial.begin(115200);
  imu.begin();
}

void loop() {
  Serial.print("Altitude: ");
  Serial.println(imu.readAltitude());
  delay(500);
}
