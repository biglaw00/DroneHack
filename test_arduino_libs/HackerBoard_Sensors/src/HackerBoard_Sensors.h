// HackerBoard Sensors Header
#ifndef HACKERBOARD_SENSORS_H
#define HACKERBOARD_SENSORS_H

#include <Arduino.h>

class HackerBoard_Sensors {
public:
    HackerBoard_Sensors();
    void begin();
    float readFilteredGyroX();
    float readAltitude();
};

#endif
