#include <SoftwareSerial.h>

SoftwareSerial mySerial(9,8);

#define DEVICE_NAME "KY001"   // 송신시 디바이스 이름을 설정합니다.
#define DATA "KY001DATA"      // 송신시 보낼데이터를 설정합니다.
#define ROLE "P"              // 송신은 P 수신은 C를 사용합니다.
#define FILTER "KY001"        // 수신을 할때 해당 디바이스 이름만 읽어옵니다.

int start = 0;

void setup() {
  Serial.begin(9600);
  mySerial.begin(9600);

  mySerial.print("AT+NAME=");   //AT 명령어는 \n 기호를 마지막으로 입력됩니다.
  mySerial.print(DEVICE_NAME);
  mySerial.print('\n');
  delay(3000);
  mySerial.print("AT+DATA=");
  mySerial.print(DATA);
  mySerial.print('\n');
  delay(3000);
  

}

void loop() {
    if(Serial.available()>0){
        mySerial.write(Serial.read());
    }
    if(mySerial.available()>0){
        Serial.write(mySerial.read());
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
