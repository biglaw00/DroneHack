// HackerBoard IR Attack Header
#ifndef HACKERBOARD_IR_ATTACK_H
#define HACKERBOARD_IR_ATTACK_H

#include <Arduino.h>

class HackerBoard_IR_Attack {
public:
    HackerBoard_IR_Attack(int irLedPin);
    void begin();
    void emitDazzlingPulse(int wavelengthNm);
private:
    int _pin;
};

#endif
