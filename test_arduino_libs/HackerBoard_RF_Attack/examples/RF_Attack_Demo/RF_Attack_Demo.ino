// HackerBoard RF Attack Example Sketch
#include <HackerBoard_RF_Attack.h>

HackerBoard_RF_Attack rfJammer(10);

void setup() {
  Serial.begin(115200);
  rfJammer.begin();
  Serial.println(F("[HackerBoard] RF Attack Module Ready"));
}

void loop() {
  Serial.println(F("[RF ATTACK] Injecting 433MHz Jamming Pulse..."));
  rfJammer.injectJammingSignal(433.92, 20);
  rfJammer.spoofDroneGPS(101, 37.5665, 126.9780);
  delay(1000);
}
