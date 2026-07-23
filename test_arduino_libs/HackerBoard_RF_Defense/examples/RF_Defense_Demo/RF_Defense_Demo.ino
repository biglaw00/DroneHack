// HackerBoard RF Defense Example Sketch
#include <HackerBoard_RF_Defense.h>

HackerBoard_RF_Defense rfFilter(11);

void setup() {
  Serial.begin(115200);
  rfFilter.begin();
  Serial.println(F("[HackerBoard] RF Defense Protocol Verifier Ready"));
}

void loop() {
  if (rfFilter.validateSignal(433.92, -70.0)) {
    Serial.println(F("[RF DEFENSE] Checksum Passed: Valid Telemetry"));
  }
  delay(500);
}
