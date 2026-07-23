// HackerBoard IR Attack Implementation
#include "HackerBoard_IR_Attack.h"

HackerBoard_IR_Attack::HackerBoard_IR_Attack(int irLedPin) {
    _pin = irLedPin;
}

void HackerBoard_IR_Attack::begin() {
    pinMode(_pin, OUTPUT);
}

void HackerBoard_IR_Attack::emitDazzlingPulse(int wavelengthNm) {
    for (int i = 0; i < 100; i++) {
        digitalWrite(_pin, HIGH);
        delayMicroseconds(13);
        digitalWrite(_pin, LOW);
        delayMicroseconds(13);
    }
}
