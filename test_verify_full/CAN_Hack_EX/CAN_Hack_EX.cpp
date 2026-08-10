//CAN_Hack_EX.cpp

#include "UltraSonic.h"

CAN_Hack_EX::CAN_Hack_EX(enum nums n){
    _variable = n;
}

void CAN_Hack_EX::func(){
    _variable++;
}
