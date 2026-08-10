//Remote_IR_EX_DEF.cpp

#include "UltraSonic.h"

Remote_IR_EX_DEF::Remote_IR_EX_DEF(enum nums n){
    _variable = n;
}

void Remote_IR_EX_DEF::func(){
    _variable++;
}
