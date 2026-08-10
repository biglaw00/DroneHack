#define REDLED 14
#define YELLOWLED 15
#define BLUELED 16


void setup()
{    
    pinMode(REDLED,OUTPUT);
    pinMode(YELLOWLED,OUTPUT);
    pinMode(BLUELED,OUTPUT);
}

void loop()
{
   digitalWrite(REDLED,HIGH); //빨강색 ON
   delay(1000);

  digitalWrite(REDLED,LOW);   //노랑색 ON
  digitalWrite(YELLOWLED,HIGH);
  delay(1000);

  digitalWrite(YELLOWLED,LOW);    //노랑색 5번 점멸
  delay(500);
  digitalWrite(YELLOWLED,HIGH);
  delay(500);
  digitalWrite(YELLOWLED,LOW);
  delay(500);
  digitalWrite(YELLOWLED,HIGH);
  delay(500);
  digitalWrite(YELLOWLED,LOW);
  delay(500);
  digitalWrite(YELLOWLED,HIGH);
  delay(500);
  digitalWrite(YELLOWLED,LOW);
  delay(500);
  digitalWrite(YELLOWLED,HIGH);
  delay(500);
  digitalWrite(YELLOWLED,LOW);
  delay(1000);

  digitalWrite(BLUELED,HIGH); //파랑색 ON
  delay(2000);


  digitalWrite(BLUELED,LOW);    //파랑색 5번 점멸
  delay(500);
  digitalWrite(BLUELED,HIGH);
  delay(500);
  digitalWrite(BLUELED,LOW);
  delay(500);
  digitalWrite(BLUELED,HIGH);
  delay(500);
  digitalWrite(BLUELED,LOW);
  delay(500);
  digitalWrite(BLUELED,HIGH);
  delay(500);
  digitalWrite(BLUELED,LOW);
  delay(500);
  digitalWrite(BLUELED,HIGH);
  delay(500);
  digitalWrite(BLUELED,LOW);
  delay(1000);
}
