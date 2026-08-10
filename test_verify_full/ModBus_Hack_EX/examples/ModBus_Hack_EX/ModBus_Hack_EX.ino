// ModBus_Hack_EX Example Sketch for HackerBoard 13-Week ModBus Hacking
#include "ModBus_Hack_EX.h"

ModBus_Hack_EX modbus(ONE);

void setup() {
  Serial.begin(9600);
  Serial.println("HackerBoard ModBus Hacking Experiment Started!");
}

void loop() {
  modbus.func();
  delay(1000);
}
