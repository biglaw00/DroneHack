#include "LiquidCrystal_I2C.h"
#include "IRremote.h"

int RECV_PIN = 2;           //IR 수신핀 설정
unsigned long data;         //IR 수신값 저장 변수 선언
int button_state = 0;       //버튼 상태 확인 변수 선언
IRrecv irrecv(RECV_PIN);    //IRrecv 인스턴스 생성  
LiquidCrystal_I2C lcd(0x27,16,2);   //LiquidCrystal_I2C 인스턴스 생성
decode_results results;             //decode_results 인스턴스 생성

void setup()
{
  Serial.begin(9600);               //시리얼 9600 설정
  Serial.println("Enabling IRin");  
  irrecv.enableIRIn();              //IR 수신 시작
  Serial.println("Enabled IRin");
  lcd.init();                       //LCD 초기화 
  lcd.backlight();                  //LCD 백락이트 동작
  lcd.print("IR Sniffing");   //LCD에 글자 표시
}

void loop() {
  if (irrecv.decode(&results)) {                    //IR 수신에 입력이 되었을 경우 
    String data = String(results.value, HEX);       //data변수에 IR수신값을 16진수로 입력
    Serial.println(data);                           //시리얼 모니터에 data변수값 표시 
    irrecv.resume(); // Receive the next value      //IR 수신 상태 초기화
    lcd.init();
    lcd.print(data);   //LCD에 글자 표시
  }
  delay(100);
}                                      
