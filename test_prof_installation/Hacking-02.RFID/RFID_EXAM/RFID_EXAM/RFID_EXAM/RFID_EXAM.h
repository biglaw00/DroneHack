//RFID_EXAM.h

#ifndef _RFID_EXAM_H_
#define _RFID_EXAM_H_

enum nums{ ONE = 1, TWO, THREE };
class RFID_EXAM{
	public :
		RFID_EXAM(enum nums n);
		void func();
	private : 
		int _variable;
};

#endif
