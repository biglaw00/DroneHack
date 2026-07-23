// HackerBoard Communication Header
#ifndef HACKERBOARD_COMMUNICATION_H
#define HACKERBOARD_COMMUNICATION_H

#include <Arduino.h>

struct NaviworksPacket {
    uint32_t droneId;
    float lat;
    float lon;
    float alt;
    uint16_t checksum;
};

class HackerBoard_Communication {
public:
    HackerBoard_Communication(HardwareSerial* serialPort);
    void begin(long baudRate);
    bool readPacket(NaviworksPacket& packet);
    bool verifyChecksum(const NaviworksPacket& packet);
private:
    HardwareSerial* _serial;
};

#endif
