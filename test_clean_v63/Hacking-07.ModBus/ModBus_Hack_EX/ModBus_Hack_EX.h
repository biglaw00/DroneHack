//ModBus_Hack_EX.h

#ifndef _ModBus_Hack_EX_H_
#define _ModBus_Hack_EX_H_

enum nums{ ONE = 1, TWO, THREE };
class ModBus_Hack_EX{
	public :
		ModBus_Hack_EX(enum nums n);
		void func();
	private : 
		int _variable;
};

#endif
