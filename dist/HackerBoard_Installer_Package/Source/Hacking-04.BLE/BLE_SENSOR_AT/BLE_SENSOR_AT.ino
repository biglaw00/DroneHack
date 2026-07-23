// 초기화 함수
void setup() { 
  Serial.begin(9600);   // baud-rate 값 설정
}


// main loop 함수
void loop() {
  Serial.print("hello world\r\n");   // 메시지 출력
  delay(1000);                             // 1초 delay 
}
