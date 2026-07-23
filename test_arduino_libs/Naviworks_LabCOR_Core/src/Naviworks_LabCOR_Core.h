// Naviworks-LabCOR HackerBoard Master Core Header
#ifndef NAVIWORKS_LABCOR_CORE_H
#define NAVIWORKS_LABCOR_CORE_H

#include <Arduino.h>

class Naviworks_LabCOR_Core {
public:
    Naviworks_LabCOR_Core();
    void begin();
    void runDiagnostics();
    void printSystemStatus();
};

#endif
