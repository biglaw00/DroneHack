// Naviworks Drone Protocol Parser Demo
#include <HackerBoard_Communication.h>

HackerBoard_Communication comm(&Serial);

void setup() {
  comm.begin(115200);
  Serial.println(F("[Naviworks] Telemetry Protocol Parser Ready"));
}

void loop() {
  NaviworksPacket pkt;
  if (comm.readPacket(pkt)) {
    if (comm.verifyChecksum(pkt)) {
      Serial.print(F("Drone #"));
      Serial.print(pkt.droneId);
      Serial.println(F(" Verified Telemetry"));
    }
  }
  delay(100);
}
