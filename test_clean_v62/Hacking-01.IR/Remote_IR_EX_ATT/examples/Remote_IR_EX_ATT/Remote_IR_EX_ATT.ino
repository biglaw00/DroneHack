#include "IRremote.h"

int RECV_PIN = 2;           //IR 수신핀 설정
unsigned long data;         //IR 수신값 저장 변수 선언
int button_state = 0;       //버튼 상태 확인 변수 선언
IRrecv irrecv(RECV_PIN);    //IRrecv 인스턴스 생성  
IRsend irsend;              //IRsend 인스턴스 생성  
decode_results results;     //decode_results 인스턴스 생성

void setup()
{
  Serial.begin(9600);       //시리얼 9600 설정
  Serial.println("Enabling IRin");
  irrecv.enableIRIn();      //IR 수신 시작
  Serial.println("Enabled IRin");
  pinMode(8,INPUT);
}

void loop() {
  
  
  if(digitalRead(8) == 1 && button_state == 0) {    //8번 첫번째 버튼이 눌린상태
      button_state = 1;
  }
  else if(digitalRead(8) == 0 && button_state == 1) { //8번 첫번째 버튼이 누른 후 다시 복귀한 상태
      Serial.println(data, HEX);    //IR 수신값 16진수로 시리얼 모니터 표시
      irsend.sendNEC(data,32);      //IR 송신
      delay(40); 
      button_state = 0;
      irrecv.enableIRIn();          //IR 수신 시작
  } 
  else if (irrecv.decode(&results)) {     //IR 수신에 입력이 되었을 경우                                         
    Serial.println(results.value, HEX);   //IR 수신값 16진수로 시리얼 모니터 표시
    if( results.value != 4294967295) {    //키가 짧은 시간에 연속으로 입력되었을 경우 무시
      data = results.value;               //data변수에 IR수신값 입력
    }
    irrecv.resume();                      //IR 수신 상태 초기화
  }
  delay(200);
}
