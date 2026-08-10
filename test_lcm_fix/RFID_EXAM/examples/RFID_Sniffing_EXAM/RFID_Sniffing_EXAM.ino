#include <SPI.h>
#include "LiquidCrystal_I2C.h"
#include "MFRC522.h"

constexpr uint8_t RST_PIN = 9;                  //SPI 리셋 핀 설정
constexpr uint8_t SS_PIN = 10;                  //SPI 선택 핀 설정

MFRC522 mfrc(SS_PIN, RST_PIN);               //MFRC522 인스턴스 생성
LiquidCrystal_I2C lcd(0x27,16,2);


void setup() {

  Serial.begin(9600);                           //시리얼 통신 시작
  SPI.begin();                                  //SPI 버스 시작
  mfrc.PCD_Init();                           //MFRC522 시작
  mfrc.PCD_DumpVersionToSerial();            //PCD의 세부정보 표시 - MFRC522 카드 세부정보 표시
  Serial.println(F("RFID Key Sniffing Ready"));
  lcd.init();                                   //LCD 초기화 
  lcd.backlight();                              //LCD 백라이트 출력
  lcd.print("RFID Sniffing");               //LCD 글자 표시
}

void print_buffer(byte buffer[])                //버퍼에 있는 16바이트를 시리얼 모니터에 표시
{
  Serial.print(String("buffer[] = {"));
  for(int i = 0; i < 16; i++){
    if(i != 0)
    Serial.print(',');
    Serial.print(buffer[i]);
  }
  Serial.print("}");
}
void loop(){
  if ( !mfrc.PICC_IsNewCardPresent() || !mfrc.PICC_ReadCardSerial() ) {   
    delay(500);
    return;                                    
  } 
  Serial.print("Card UID:"); // 태그의 UID출력
  for (byte i = 0; i < 4; i++) { // 태그의 ID출력하는 반복문.태그의 ID사이즈(4)까지
    Serial.print(mfrc.uid.uidByte[i], HEX);
    Serial.print(" "); 
  }
  Serial.println(); 

   delay(2000);
}
