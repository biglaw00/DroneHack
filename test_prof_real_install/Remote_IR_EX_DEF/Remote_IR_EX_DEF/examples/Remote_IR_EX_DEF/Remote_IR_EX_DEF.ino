#include "LiquidCrystal_I2C.h"
#include "IRremote.h"

#define Buzzer  7                   //부저 사용 핀 선언
#define REDLED 14                    //3색 LED 핀 선언
#define YELLOWLED 15
#define BLUELED 16
int RECV_PIN = 2;                   //IR 수신 핀 설정
int button_state = 0;               //버튼 상태 확인 변수 선언
int buzzer_value = 400;             //부저 기본 음역대 변수 선언
IRrecv irrecv(RECV_PIN);            //IRrecv 인스턴스 생성     
LiquidCrystal_I2C lcd(0x27,16,2);   //LiquidCrystal_I2C 인스턴스 생성
decode_results results;             //decode_results 인스턴스 생성



void setup()
{

  pinMode(REDLED,OUTPUT);           //3색 LED 출력핀 설정
  pinMode(YELLOWLED,OUTPUT);
  pinMode(BLUELED,OUTPUT);
  pinMode(Buzzer,OUTPUT);           //부져 출력핀 설정
  Serial.begin(9600);               //시리얼 9600 설정
  Serial.println("Enabling IRin");  
  irrecv.enableIRIn();              //IR 수신 시작
  Serial.println("Enabled IRin");
  lcd.init();                       //LCD 초기화 
  lcd.backlight();                  //LCD 백락이트 동작
  lcd.print("Hacker Board IR");   //LCD에 글자 표시
}

void loop() {
  if (irrecv.decode(&results)) {                    //IR 수신에 입력이 되었을 경우 
    String data = String(results.value, HEX);       //data변수에 IR수신값을 16진수로 입력
    Serial.println(data);                           //시리얼 모니터에 data변수값 표시  
    if(data == "ffc23d" && button_state == 0)       //리모컨의 (>||)버튼이 한 번눌렸을 때 - 전원 ON
    {
      lcd.clear();                                  //LCD 표기된 글자 지우기
      digitalWrite(REDLED,HIGH);                    //3색 LED 켜기
      digitalWrite(YELLOWLED,HIGH);
      digitalWrite(BLUELED,HIGH);
      button_state = 1;                             //버튼 1번 눌림 상태
      lcd.print("ON");                              //LCD에 글자 표시
    }
    else if(data == "ffc23d" && button_state == 1)  //리모컨의 (>||)버튼이 두 번눌렸을 때  - 전원 OFF
    {
      lcd.clear();                                  //LCD 표기된 글자 지우기
      digitalWrite(REDLED,LOW);                     //3색 LED 끄기
      digitalWrite(YELLOWLED,LOW);
      digitalWrite(BLUELED,LOW);
      button_state = 0;                             //버튼 눌림 상태 초기화
      lcd.print("OFF");                             //LCD에 글자 표시
    }
    else if(data == "ffe01f" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (-)버튼이 눌렸을 때 
    {
      lcd.clear();                                  //LCD 표기된 글자 지우기
      buzzer_value = buzzer_value - 50;             //부저 음역대 50Hz만큼 낮추기
      tone(Buzzer,buzzer_value,500);                //부저 0.5초동안 작동
      lcd.print("Buzzer Down");                     //LCD에 글자 표시
    }
    else if(data == "ffa857" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (+)버튼이 눌렸을 때 
    {
      lcd.clear();                                  //LCD 표기된 글자 지우기
      buzzer_value = buzzer_value + 50;             //부저 음역대 50Hz만큼 올리기
      tone(Buzzer,buzzer_value,500);                //부저 0.5초동안 작동
      lcd.print("Buzzer Up");                       //LCD에 글자 표시
    }
    else if(data == "ffa25d" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (CH-)버튼이 눌렸을 때 
    {
      lcd.clear();                                  //LCD 표기된 글자 지우기
      lcd.print("CH-");                             //LCD에 글자 표시
    }
    else if(data == "ff629d" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (CH)버튼이 눌렸을 때 
    {
      lcd.clear();                             
      lcd.print("CH");                            
    }
    else if(data == "ffe21d" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (CH+)버튼이 눌렸을 때
    {
      lcd.clear();                             
      lcd.print("CH+");                          
    }
    else if(data == "ff22dd" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (|<<)버튼이 눌렸을 때
    {
      lcd.clear();                        
      lcd.print("|<<");                             
    }
    else if(data == "ff02fd" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (>>|)버튼이 눌렸을 때
    {
      lcd.clear();                               
      lcd.print(">>|");                           
    }
    else if(data == "ff906f" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (EQ)버튼이 눌렸을 때
    {
      lcd.clear();                                 
      lcd.print("EQ");                            
    }
    else if(data == "ff6897" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (0)버튼이 눌렸을 때
    {
      lcd.clear();                            
      lcd.print("0");                             
    }
    else if(data == "ff9867" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (100+)버튼이 눌렸을 때
    {
      lcd.clear();                                
      lcd.print("100+");                           
    }
    else if(data == "ffb04f" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (100-)버튼이 눌렸을 때
    {
      lcd.clear();                                
      lcd.print("200+");                          
    }
    else if(data == "ff30cf" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (1)버튼이 눌렸을 때
    {
      lcd.clear();                                 
      lcd.print("1");                            
    }
    else if(data == "ff18e7" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (2)버튼이 눌렸을 때
    {
      lcd.clear();                                  
      lcd.print("2");
    }
    else if(data == "ff7a85" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (3)버튼이 눌렸을 때
    {
      lcd.clear();                                 
      lcd.print("3");
    }
    else if(data == "ff10ef" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (4)버튼이 눌렸을 때
    {
      lcd.clear();                                 
      lcd.print("4");
    }
    else if(data == "ff38c7" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (5)버튼이 눌렸을 때
    {
      lcd.clear();                                
      lcd.print("5");
    }
    else if(data == "ff5aa5" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (6)버튼이 눌렸을 때
    {
      lcd.clear();                              
      lcd.print("6");
    }
    else if(data == "ff42bd" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (7)버튼이 눌렸을 때
    {
      lcd.clear();                                 
      lcd.print("7");
    }
    else if(data == "ff4ab5" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (8)버튼이 눌렸을 때
    {
      lcd.clear();
      lcd.print("8");
    }
    else if(data == "ff52ad" && button_state == 1)  //전원이 켜진 상태에 리모컨의 (9)버튼이 눌렸을 때
    {
      lcd.clear();
      lcd.print("9");
    }
    irrecv.resume(); // Receive the next value      //IR 수신 상태 초기화
  }
  delay(100);
}
