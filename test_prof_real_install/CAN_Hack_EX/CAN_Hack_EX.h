//CAN_Hack_EX.h

#ifndef _CAN_Hack_EX_H_
#define _CAN_Hack_EX_H_

enum nums{ ONE = 1, TWO, THREE };
class CAN_Hack_EX{
	public :
		CAN_Hack_EX(enum nums n);
		void func();
	private : 
		int _variable;
};

#endif
