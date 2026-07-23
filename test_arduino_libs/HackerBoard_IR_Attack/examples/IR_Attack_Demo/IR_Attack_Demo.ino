// HackerBoard IR Attack Example Sketch
#include <HackerBoard_IR_Attack.h>

HackerBoard_IR_Attack irDazzler(3);

void setup() {
  Serial.begin(115200);
  irDazzler.begin();
}

void loop() {
  irDazzler.emitDazzlingPulse(940);
  delay(500);
}
