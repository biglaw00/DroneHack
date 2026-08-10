#include <SoftwareSerial.h>

SoftwareSerial mySerial(3,4);


void setup() {
  Serial.begin(9600);
  mySerial.begin(9600);
  Serial.println("START");
}
void loop() {

  if(mySerial.available()>0){
    String command = mySerial.readStringUntil('\n');
    Serial.println(command);
  }
}
