#include "LiquidCrystal_I2C.h"
#include "IRremote.h"

int RECV_PIN = 2;           //IR 수신핀 설정
unsigned long data;         //IR 수신값 저장 변수 선언
int button_state = 0;       //버튼 상태 확인 변수 선언
IRrecv irrecv(RECV_PIN);    //IRrecv 인스턴스 생성  
IRsend irsend;              //IRsend 인스턴스 생성  
decode_results results;     //decode_results 인스턴스 생성
LiquidCrystal_I2C lcd(0x27,16,2);   //LiquidCrystal_I2C 인스턴스 생성


#define ON 0xffc23d

void setup()
{
  Serial.begin(9600);               //시리얼 9600 설정
  Serial.println("Enabling IRin");  
  irrecv.enableIRIn();              //IR 수신 시작
  Serial.println("Enabled IRin");
  lcd.init();                       //LCD 초기화 
  lcd.backlight();                  //LCD 백락이트 동작
  lcd.print("IR Attack");   //LCD에 글자 표시
}


void loop() {

  irsend.sendSony(ON,32);        //IR (>||)송신  
  lcd.init();                       //LCD 초기화 
  lcd.print(ON, HEX);   //LCD에 글자 16진수로 표시
  delay(3000);                         //10초 지연
}                                      
