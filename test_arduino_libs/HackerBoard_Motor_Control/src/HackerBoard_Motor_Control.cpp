// HackerBoard Motor Control Implementation
#include "HackerBoard_Motor_Control.h"

HackerBoard_Motor_Control::HackerBoard_Motor_Control(int escPin) {
    _pin = escPin;
}

void HackerBoard_Motor_Control::begin() {
    pinMode(_pin, OUTPUT);
}

void HackerBoard_Motor_Control::setMotorSpeed(int microseconds) {
    if (microseconds < 1000) microseconds = 1000;
    if (microseconds > 2000) microseconds = 2000;
    digitalWrite(_pin, HIGH);
    delayMicroseconds(microseconds);
    digitalWrite(_pin, LOW);
}

void HackerBoard_Motor_Control::failSafeLock() {
    setMotorSpeed(1000); // Idle ESC
}
