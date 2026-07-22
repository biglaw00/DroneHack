// HackerBoard RF Attack Simulation Library
#include <iostream>
#include "naviworks_labcor_core.h"

namespace HackerBoard::Attack::RF {
    void InjectJammingSignal(double frequency_mhz, int power_dbm) {
        std::cout << "[RF ATTACK] Injecting Jamming Signal on " << frequency_mhz << " MHz (" << power_dbm << " dBm)\n";
    }

    void SpoofDroneGPS(uint32_t target_id, double fake_lat, double fake_lon) {
        std::cout << "[RF ATTACK] Spoofing GPS for Drone #" << target_id << " -> Lat: " << fake_lat << ", Lon: " << fake_lon << "\n";
    }
}
