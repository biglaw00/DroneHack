//RFID_EXAM.cpp

#include "UltraSonic.h"

RFID_EXAM::RFID_EXAM(enum nums n){
    _variable = n;
}

void RFID_EXAM::func(){
    _variable++;
}
