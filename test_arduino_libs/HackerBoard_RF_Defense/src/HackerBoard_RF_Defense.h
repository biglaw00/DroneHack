// HackerBoard Arduino RF Defense Library Header
#ifndef HACKERBOARD_RF_DEFENSE_H
#define HACKERBOARD_RF_DEFENSE_H

#include <Arduino.h>

class HackerBoard_RF_Defense {
public:
    HackerBoard_RF_Defense(int receiverPin);
    void begin();
    bool validateSignal(double frequencyMHz, double minSignalStrength);
    void filterSpoofedPackets();
private:
    int _pin;
};

#endif
