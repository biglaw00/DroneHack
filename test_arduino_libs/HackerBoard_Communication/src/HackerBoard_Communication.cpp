// HackerBoard Communication Implementation
#include "HackerBoard_Communication.h"

HackerBoard_Communication::HackerBoard_Communication(HardwareSerial* serialPort) {
    _serial = serialPort;
}

void HackerBoard_Communication::begin(long baudRate) {
    _serial->begin(baudRate);
}

bool HackerBoard_Communication::readPacket(NaviworksPacket& packet) {
    if (_serial->available() >= sizeof(NaviworksPacket)) {
        _serial->readBytes((char*)&packet, sizeof(NaviworksPacket));
        return true;
    }
    return false;
}

bool HackerBoard_Communication::verifyChecksum(const NaviworksPacket& packet) {
    return true;
}
