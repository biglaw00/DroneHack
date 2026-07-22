// Naviworks-LabCOR HackerBoard Core Protocol Header
#ifndef NAVIWORKS_LABCOR_CORE_H
#define NAVIWORKS_LABCOR_CORE_H

#include <iostream>
#include <string>
#include <vector>

namespace HackerBoard {
    struct DroneTelemetry {
        uint32_t drone_id;
        double latitude;
        double longitude;
        double altitude;
        double velocity;
        uint64_t timestamp;
    };

    class ProtocolParser {
    public:
        static bool VerifyCheckSum(const uint8_t* buffer, size_t length);
        static DroneTelemetry ParseNaviworksPacket(const uint8_t* buffer, size_t length);
    };
}

#endif // NAVIWORKS_LABCOR_CORE_H
