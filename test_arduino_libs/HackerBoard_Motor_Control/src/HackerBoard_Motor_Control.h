// HackerBoard Motor Control Header
#ifndef HACKERBOARD_MOTOR_CONTROL_H
#define HACKERBOARD_MOTOR_CONTROL_H

#include <Arduino.h>

class HackerBoard_Motor_Control {
public:
    HackerBoard_Motor_Control(int escPin);
    void begin();
    void setMotorSpeed(int microseconds);
    void failSafeLock();
private:
    int _pin;
};

#endif
