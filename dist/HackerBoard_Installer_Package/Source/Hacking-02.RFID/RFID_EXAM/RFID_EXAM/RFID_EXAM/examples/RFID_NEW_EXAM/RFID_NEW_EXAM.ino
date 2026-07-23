#include <SPI.h>
#include "LiquidCrystal_I2C.h"
#include "MFRC522.h"

constexpr uint8_t RST_PIN = 9;                  //SPI 리셋 핀 설정
constexpr uint8_t SS_PIN = 10;                  //SPI 선택 핀 설정

MFRC522 mfrc522(SS_PIN, RST_PIN);               //MFRC522 인스턴스 생성
LiquidCrystal_I2C lcd(0x27,16,2);  


void setup() {
  Serial.begin(9600);                           //시리얼 통신 시작
  SPI.begin();                                  //SPI 버스 시작
  mfrc522.PCD_Init();                           //MFRC522 시작
  lcd.init();                                   //LCD 초기화 
  lcd.backlight();                              //LCD 백라이트 출력
  lcd.print("New RFID");               //LCD 글자 표시
}

void loop(){


}
