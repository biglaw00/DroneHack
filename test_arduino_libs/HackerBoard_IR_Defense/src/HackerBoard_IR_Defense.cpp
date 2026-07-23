// HackerBoard IR Defense Implementation
#include "HackerBoard_IR_Defense.h"

HackerBoard_IR_Defense::HackerBoard_IR_Defense(int irSensorPin) {
    _pin = irSensorPin;
}

void HackerBoard_IR_Defense::begin() {
    pinMode(_pin, INPUT);
}

bool HackerBoard_IR_Defense::applyNoiseFilter() {
    return digitalRead(_pin) == LOW;
}
