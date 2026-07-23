#include <SPI.h>
#include "MFRC522.h"

constexpr uint8_t RST_PIN = 9;                              //SPI 리셋 핀 설정
constexpr uint8_t SS_PIN = 10;                              //SPI 선택 핀 설정
MFRC522 mfrc522(SS_PIN, RST_PIN);                           //MFRC522 인스턴스 생성

#define NEW_UID {0x6D, 0x6E, 0x8D, 0x1A} // Set your new UID here! 
MFRC522::MIFARE_Key key;


void setup() {
  Serial.begin(9600);                                        //시리얼 통신 시작
  SPI.begin();                                               //SPI 버스 시작
  mfrc522.PCD_Init();                                        //MFRC522 시작
  mfrc522.PCD_DumpVersionToSerial();                         //PCD의 세부정보 표시 - MFRC522 카드 세부정보 표시
  Serial.println(F("Your RFID TAG UID change, Ready!"));
}


void loop() {  
 if ( ! mfrc522.PICC_IsNewCardPresent() || ! mfrc522.PICC_ReadCardSerial() ) {
    delay(50);
    return;
  }
  Serial.print(F("Card UID:"));
  for (byte i = 0; i < 4; i++) {
    Serial.print(mfrc522.uid.uidByte[i] < 0x10 ? " 0" : " ");
    Serial.print(mfrc522.uid.uidByte[i], HEX);
  } 
  Serial.println();
    // Set new UID
    byte newUid[] = NEW_UID;
    if ( mfrc522.MIFARE_SetUid(newUid, (byte)4, true) ) {
    Serial.println(F("Wrote new UID to card."));
  } 
  mfrc522.PICC_HaltA();
  if ( ! mfrc522.PICC_IsNewCardPresent() || ! mfrc522.PICC_ReadCardSerial() ) {
   return;  }
  Serial.print(F("New UID and contents:"));
  for (byte i = 0; i < 4; i++) {
    Serial.print(mfrc522.uid.uidByte[i] < 0x10 ? " 0" : " ");
    Serial.print(mfrc522.uid.uidByte[i], HEX);
  } 
  Serial.println();
  delay(2000);
} 

