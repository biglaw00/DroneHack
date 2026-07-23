// HackerBoard IR Defense Example Sketch
#include <HackerBoard_IR_Defense.h>

HackerBoard_IR_Defense irFilter(2);

void setup() {
  Serial.begin(115200);
  irFilter.begin();
}

void loop() {
  if (irFilter.applyNoiseFilter()) {
    Serial.println(F("[IR DEFENSE] Signal Clean"));
  }
  delay(300);
}
