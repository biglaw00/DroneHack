int redLED = 5; // 적색 LED 를 11번 핀에 연결
int yellowLED = 6;// 노란색 LED를 10번 핀에 연결
int greenLED = 7;// 초록색 LED를 8번 핀에 연결
     
void setup()
{
    pinMode(redLED, OUTPUT); // 11번핀을 출력으로 설정
     pinMode(yellowLED, OUTPUT); //10번핀을 출력으로 설정
     pinMode(greenLED, OUTPUT); //8번핀을 출력으로 설정
    // 시리얼 통신을 준비합니다.
    Serial.begin(19200); // (19200)의 통신속도로 통신을 시작합니다.

}
     
void loop()
{     
      Serial.println("Enter LED Number '1', '2', '3' or 'x' to clear");
      delay(1000);
    // 시리얼 통신으로 문자를 입력하기 위한 준비를 합니다. 
    if (Serial.available() > 0) 
    {
        // read incoming serial data:
        char input = Serial.read();        
        if (input == '1') // 만약 1 이라는 문자를 입력 받으면 
        {
           digitalWrite(redLED, HIGH);// 적색을 켜고
           digitalWrite(yellowLED, LOW); // 나머지를 끕니다.
           digitalWrite(greenLED, LOW); 
        }
        if (input == '2') // 만약 2라는 문자를 입력 받으면 
        {
            digitalWrite(redLED, LOW);
            digitalWrite(yellowLED, HIGH); //황색을 켜고 나머지를 끕니다.
            digitalWrite(greenLED, LOW);
        }
        if (input == '3')//만약 3이라는 문자를 입력 받으면 
        {
            digitalWrite(redLED, LOW);
            digitalWrite(yellowLED, LOW); // 초록색을 켜고 나머지를 끕니다.
            digitalWrite(greenLED, HIGH);
        }
        if (input == 'x')//만약 3이라는 문자를 입력 받으면 
        {
            digitalWrite(redLED, LOW);
            digitalWrite(yellowLED, LOW); // 초록색을 켜고 나머지를 끕니다.
            digitalWrite(greenLED, LOW);
        }
   }
}
