//Remote_IR_EX_ATT.h

#ifndef _Remote_IR_EX_ATT_H_
#define _Remote_IR_EX_ATT_H_

enum nums{ ONE = 1, TWO, THREE };
class Remote_IR_EX_ATT{
	public :
		Remote_IR_EX_ATT(enum nums n);
		void func();
	private : 
		int _variable;
};

#endif
