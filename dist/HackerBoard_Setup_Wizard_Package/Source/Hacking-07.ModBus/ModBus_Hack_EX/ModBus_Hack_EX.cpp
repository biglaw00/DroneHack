//ModBus_Hack_EX.cpp

#include "UltraSonic.h"

ModBus_Hack_EX::ModBus_Hack_EX(enum nums n){
    _variable = n;
}

void ModBus_Hack_EX::func(){
    _variable++;
}
