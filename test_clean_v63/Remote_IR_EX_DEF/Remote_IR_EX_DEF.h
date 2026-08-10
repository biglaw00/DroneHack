//Remote_IR_EX_DEF.h

#ifndef _Remote_IR_EX_DEF_H_
#define _Remote_IR_EX_DEF_H_

enum nums{ ONE = 1, TWO, THREE };
class Remote_IR_EX_DEF{
	public :
		Remote_IR_EX_DEF(enum nums n);
		void func();
	private : 
		int _variable;
};

#endif
