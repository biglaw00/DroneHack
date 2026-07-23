// HackerBoard Arduino RF Attack Library Header
#ifndef HACKERBOARD_RF_ATTACK_H
#define HACKERBOARD_RF_ATTACK_H

#include <Arduino.h>

class HackerBoard_RF_Attack {
public:
    HackerBoard_RF_Attack(int transmitterPin);
    void begin();
    void injectJammingSignal(double frequencyMHz, int powerDBm);
    void spoofDroneGPS(uint32_t droneId, double latitude, double longitude);
private:
    int _pin;
};

#endif
