#include <SoftwareSerial.h>

SoftwareSerial mySerial(9,8);

#define DEVICE_NAME "KY001"   // 송신시 디바이스 이름을 설정합니다.
#define DATA "KY001DATA"      // 송신시 보낼데이터를 설정합니다.
#define ROLE "C"              // 송신은 P 수신은 C를 사용합니다.
#define FILTER "KY001"        // 수신을 할때 해당 디바이스 이름만 읽어옵니다.

void setup() {
  Serial.begin(9600);
  mySerial.begin(9600);
  
  mySerial.print("AT+FILTER=");   //AT 명령어는 \n 기호를 마지막으로 입력됩니다.
  mySerial.print(FILTER);
  mySerial.print('\n');
  delay(3000);


}
int start = 0;
void loop() {

  if(Serial.available()>0){
    mySerial.write(Serial.read());
  }

  if(mySerial.available()>0){
    //Serial.write(mySerial.read());
    String inString = mySerial.readStringUntil('\n'); // 읽어온 수신데이터를 저장합니다.
    Serial.println(inString);
    if(inString == "KY001DATA")                       // 데이터가 맞는지 확인합니다.
    {
      Serial.println("RX-OK");                  // 데이터가 맞을시 동작합니다.
    }
    else
    {
      Serial.println("RX-ERROR");                  // 데이터가 맞을시 동작합니다.
    }
    
    if(start == 0)                                    // 블루투스와 통신이 된 후 송수신을 설정합니다.
    {
      mySerial.print("AT+ROLE=");
      mySerial.print(ROLE);
      mySerial.print('\n');

      delay(1000);
      start = 1;
    }

  }
  
}
