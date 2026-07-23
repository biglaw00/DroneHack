// HackerBoard IR Defense Header
#ifndef HACKERBOARD_IR_DEFENSE_H
#define HACKERBOARD_IR_DEFENSE_H

#include <Arduino.h>

class HackerBoard_IR_Defense {
public:
    HackerBoard_IR_Defense(int irSensorPin);
    void begin();
    bool applyNoiseFilter();
private:
    int _pin;
};

#endif
