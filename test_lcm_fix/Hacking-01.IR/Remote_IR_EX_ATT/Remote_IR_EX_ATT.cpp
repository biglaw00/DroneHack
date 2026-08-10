//Remote_IR_EX_ATT.cpp

#include "UltraSonic.h"

Remote_IR_EX_ATT::Remote_IR_EX_ATT(enum nums n){
    _variable = n;
}

void Remote_IR_EX_ATT::func(){
    _variable++;
}
