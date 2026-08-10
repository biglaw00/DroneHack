//HW_Keylogger_EX.h

#ifndef _HW_Keylogger_EX_H_
#define _HW_Keylogger_EX_H_

enum nums{ ONE = 1, TWO, THREE };
class HW_Keylogger_EX{
	public :
		HW_Keylogger_EX(enum nums n);
		void func();
	private : 
		int _variable;
};

#endif
