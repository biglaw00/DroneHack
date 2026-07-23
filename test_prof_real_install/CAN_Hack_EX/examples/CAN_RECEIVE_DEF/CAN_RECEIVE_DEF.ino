#include "mcp_can.h"
#include <SPI.h>
#include "LiquidCrystal_I2C.h"

#define PID_FUEL_STATE 3
#define PID_VEHICLE_SPEED 19
#define PID_VEHICLE_HORN 201
#define PID_HENDEL_LEFT 216
#define PID_HENDEL_RIGHT 217

#define CAN_ID_PID 0x7DF
#define CAN_ID_RESPON 0x7E8
#define CAN0_INT 9
MCP_CAN CAN0(10);
LiquidCrystal_I2C lcd(0x27,16,2); 

long unsigned int rxId;
unsigned char len = 0;
unsigned char rxBuf[8];
char msgString[128];  

int fuel_value=100;
int speed = 0;
int angle = 90;
int state = 0;

void sendPID(unsigned char __pid, int vaule)
{
  unsigned char tmp[8] = {0x02, 0x01, __pid, vaule, 0xcc, 0xcc, 0xcc, 0xcc};

  byte sndStat = CAN0.sendMsgBuf(CAN_ID_PID, 0, 8, tmp);

  if (sndStat == CAN_OK) {
    //Serial.print("PID sent: 0x");
    //Serial.println(__pid, HEX);
  }
  else {
    Serial.println("Error Sending Message...");
  }
  delay(30);
}

void sendRespon(unsigned char __pid, int vaule)
{
  unsigned char tmp[8] = {0x02, 0x01, __pid, 0x01, vaule, 0xcc, 0xcc, 0xcc};

  byte sndStat = CAN0.sendMsgBuf(CAN_ID_RESPON, 0, 8, tmp);

  if (sndStat == CAN_OK) {
    //Serial.print("PID sent: 0x");
    //Serial.println(__pid, HEX);
  }
  else {
    Serial.println("Error Sending Message...");
  }
  delay(30);
}

void setup() {
    pinMode(A3,INPUT);
    pinMode(A6,INPUT);
    pinMode(A7,INPUT);

    Serial.begin(9600);

    // Initialize MCP2515 running at 16MHz with a baudrate of 500kb/s and the masks and filters disabled.
    if (CAN0.begin(MCP_STDEXT, CAN_500KBPS, MCP_16MHZ) == CAN_OK) { //< -------- - CHANGE if using different board
      Serial.println("MCP2515 Initialized Successfully!");
    }
    else {
      Serial.println("Error Initializing MCP2515...");
      while (1);
    }

    //initialise mask and filter to allow only receipt of 0x7xx CAN IDs
    CAN0.init_Mask(0, 0, 0x07000000);              // Init first mask...
    CAN0.init_Mask(1, 0, 0x07000000);              // Init second mask...

    
    for (uint8_t i = 0; i < 6; ++i) {
      CAN0.init_Filt(i, 0, 0x07000000);           //Init filters
    }
    
    CAN0.setMode(MCP_NORMAL);                     // Set operation mode to normal so the MCP2515 sends acks to received data.

    pinMode(CAN0_INT, INPUT);                    // Configuring pin for /INT input

    Serial.println("Sending and Receiving OBD-II_PIDs Example...");
    lcd.init(); 
    lcd.backlight();
}

void fuel_check(){
  lcd.clear();
  String val ="Fule = "+String(fuel_value)+"%";
  lcd.print(val);
  fuel_value = fuel_value - random(1,5);
  if(fuel_value < 0)
  {
    fuel_value = 0;
  }
  //Serial.println(val);
}

void speed_angle_lcd(){
  lcd.clear();
  lcd.setCursor(0,0);
  String val ="Speed = "+String(speed);
  lcd.print(val);
  lcd.setCursor(0,1);
  String val2 ="Angle = "+String(angle);
  lcd.print(val2);
}

void loop() {
    //request coolant temp
  //sendPID(PID_COOLANT_TEMP);
  if(digitalRead(A3) == 1)
  {
    tone(7,500);
    delay(500);
    noTone(7);
    sendPID(PID_VEHICLE_HORN,0);
    sendRespon(PID_VEHICLE_HORN,19);
  }
  if(analogRead(A6)<10)
  {
    angle++;
    if(angle>180)
    {
      angle=180;
    }
    speed_angle_lcd();
    sendPID(PID_HENDEL_RIGHT,angle);
    sendRespon(PID_HENDEL_RIGHT,angle);
  }
  else if(analogRead(A6)>1000)
  {
    angle--;
    if(angle<0)
    {
      angle = 0;
    }
    speed_angle_lcd();
    sendPID(PID_HENDEL_LEFT,angle);
    sendRespon(PID_HENDEL_LEFT,angle);
  }
  if(analogRead(A1)>1000)
  {
    speed++;
    if(speed>200)
    {
      speed=200;
    }
    speed_angle_lcd();
    sendPID(PID_VEHICLE_SPEED,speed);
    sendRespon(PID_VEHICLE_SPEED,speed);
  }
  else if(analogRead(A7)<10)
  {
    speed--;
    if(speed<0)
    {
      speed=0;
    }
    speed_angle_lcd();
    sendPID(PID_VEHICLE_SPEED,speed);
    sendRespon(PID_VEHICLE_SPEED,speed);
  }
  int button = digitalRead(8);
  if(state != button)
  {
    state = button;
    if(button ==1)
    {
      fuel_check();
      sendPID(PID_FUEL_STATE,0);
      sendRespon(PID_FUEL_STATE,fuel_value);
    }
  }

  if (!digitalRead(CAN0_INT)) {                      // If CAN0_INT pin is low, read receive buffer
    CAN0.readMsgBuf(&rxId, &len, rxBuf);      // Read data: len = data length, buf = data byte(s)

    sprintf(msgString, "Standard ID: 0x%.3lX, DLC: %1d, Data: ", rxId, len);
    //Serial.print(msgString);

    for (byte i = 0; i < len; i++) {
      sprintf(msgString, " 0x%.2X", rxBuf[i]);
      //Serial.print(msgString);
    }
    //Serial.println("");

    //Serial.println(rxBuf[2]);
    if(rxBuf[2] == PID_FUEL_STATE)
    {
      fuel_check();
      sendPID(PID_FUEL_STATE,0);
      sendRespon(PID_FUEL_STATE,fuel_value);
    }
    else if(rxBuf[2] == PID_VEHICLE_SPEED)
    {
      if(rxBuf[3] != 0 && rxBuf[3] <= 200)
        {
          speed = rxBuf[3];
        }
      speed_angle_lcd();
      sendPID(PID_VEHICLE_SPEED,speed);
      sendRespon(PID_VEHICLE_SPEED,speed);
    }
    else if(rxBuf[2] == PID_VEHICLE_HORN)
    {
      tone(7,500);
      delay(500);
      noTone(7);
      sendPID(PID_VEHICLE_HORN,0);
      sendRespon(PID_VEHICLE_HORN,19);
    }
    else if(rxBuf[2] == PID_HENDEL_RIGHT)
    {
      if(rxBuf[3] != 0)
        {
          if(rxBuf[3] >= 90 && rxBuf[3] <= 180)
          {
            angle = rxBuf[3];
          }
        }
      speed_angle_lcd();
      sendPID(PID_HENDEL_RIGHT,angle);
      sendRespon(PID_HENDEL_RIGHT,angle);
    }
    else if(rxBuf[2] == PID_HENDEL_LEFT)
    {
      if(rxBuf[3] != 0)
        {
          if(rxBuf[3] >= 0 && rxBuf[3] <= 90)
          {
            angle = rxBuf[3];
          }
        }
      speed_angle_lcd();
      sendPID(PID_HENDEL_LEFT,angle);
      sendRespon(PID_HENDEL_LEFT,angle);
    }
    else
    {
      
      unsigned char tmp[8] = {0x02, 0x7F, 0x33, 0x00, 0xcc, 0xcc, 0xcc, 0xcc};

      CAN0.sendMsgBuf(CAN_ID_RESPON, 0, 8, tmp);
    }
  }
  delay(40);
}
