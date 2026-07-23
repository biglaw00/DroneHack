// Naviworks-LabCOR Master Integrated HackerBoard Demo
#include <Naviworks_LabCOR_Core.h>

Naviworks_LabCOR_Core hackerBoard;

void setup() {
  Serial.begin(115200);
  hackerBoard.begin();
  hackerBoard.runDiagnostics();
}

void loop() {
  hackerBoard.printSystemStatus();
  delay(2000);
}
