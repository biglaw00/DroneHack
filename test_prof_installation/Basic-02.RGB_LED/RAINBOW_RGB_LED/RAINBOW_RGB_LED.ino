#define redPin 14
#define greenPin 15
#define bluePin 16

int Color[7][3] = {{255,0,0},{255,50,0},{255,255,0},{0,255,0},{0,0,255},{0,5,70},{100,0,255}};

void setup( ) 			
{
  pinMode(redPin, OUTPUT);
  pinMode(greenPin, OUTPUT);
  pinMode(bluePin, OUTPUT);  
}


void loop( ) {
  for(int ColorNo=0; ColorNo<7; ColorNo++)
  {
    analogWrite(redPin, Color[ColorNo][0]);
    analogWrite(greenPin, Color[ColorNo][1]);
    analogWrite(bluePin, Color[ColorNo][2]);
    delay(1000);
  }
}
