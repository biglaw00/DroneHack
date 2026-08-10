//HW_Keylogger_EX.cpp

#include "UltraSonic.h"

HW_Keylogger_EX::HW_Keylogger_EX(enum nums n){
    _variable = n;
}

void HW_Keylogger_EX::func(){
    _variable++;
}
