// HackerBoard Arduino RF Attack Library Implementation
#include "HackerBoard_RF_Attack.h"

HackerBoard_RF_Attack::HackerBoard_RF_Attack(int transmitterPin) {
    _pin = transmitterPin;
}

void HackerBoard_RF_Attack::begin() {
    pinMode(_pin, OUTPUT);
    digitalWrite(_pin, LOW);
}

void HackerBoard_RF_Attack::injectJammingSignal(double frequencyMHz, int powerDBm) {
    for(int i=0; i<10; i++) {
        digitalWrite(_pin, HIGH);
        delayMicroseconds(500);
        digitalWrite(_pin, LOW);
        delayMicroseconds(500);
    }
}

void HackerBoard_RF_Attack::spoofDroneGPS(uint32_t droneId, double latitude, double longitude) {
    // Transmit telemetry spoof packet
    digitalWrite(_pin, HIGH);
    delayMicroseconds(1000);
    digitalWrite(_pin, LOW);
}
