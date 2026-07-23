#define redPin 14
#define greenPin 15
#define bluePin 16

void setup( ) 			
{
  pinMode(redPin, OUTPUT);
  pinMode(greenPin, OUTPUT);
  pinMode(bluePin, OUTPUT);  
}


void loop( ) {
  setColor(1, 0, 0);  // 빨강
  setColor(0, 1, 0);  // 녹색
  setColor(0, 0, 1);  // 파랑
  setColor(1, 1, 0);  // 노랑
  setColor(1, 0, 1);  // 자홍
  setColor(0, 1, 1);  // 청록
  setColor(1, 1, 1);  // 흰색
}
void setColor(int red, int green, int blue) {
  digitalWrite(redPin, red);
  digitalWrite(greenPin, green);
  digitalWrite(bluePin, blue);  
  delay(1000);
}
