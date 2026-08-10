#include "mcp_can.h"
#include <SPI.h>

#define CAN_ID_PID 0x7df
#define CAN0_INT 9
MCP_CAN CAN0(10);

long unsigned int rxId;
unsigned char len = 0;
unsigned char rxBuf[8];
char msgString[128];  

void sendPID(unsigned char __pid, int vaule)
{
  unsigned char tmp[8] = {0x02, 0x01, __pid, vaule, 0, 0, 0, 0};

  byte sndStat = CAN0.sendMsgBuf(CAN_ID_PID, 0, 8, tmp);

  if (sndStat == CAN_OK) {
    Serial.print("PID sent: 0x");
    Serial.println(__pid, HEX);
  }
  else {
    Serial.println("Error Sending Message...");
  }
}

void setup() {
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
}

void loop() {
  if (!digitalRead(CAN0_INT)) {                      // If CAN0_INT pin is low, read receive buffer
    CAN0.readMsgBuf(&rxId, &len, rxBuf);      // Read data: len = data length, buf = data byte(s)

    sprintf(msgString, "Standard ID: 0x%.3lX, DLC: %1d, Data: ", rxId, len);
    Serial.print(msgString);
    for (byte i = 0; i < len; i++) {
      sprintf(msgString, " 0x%.2X", rxBuf[i]);
      Serial.print(msgString);
    }
    Serial.println("");
  }

  if(Serial.available()>0)
  {
    char data1[3];
    char data2[3];

    String command = Serial.readStringUntil('\n');
    const char* str = command.c_str();
    String mystring[2];
    char* itr = strtok(str, " ");
    for(int i=0; i<2; i++)
    {
      mystring[i] = itr;
      itr = strtok(NULL, " "); 
    }

    mystring[0].substring(2,5).toCharArray(data1, 3);
    mystring[1].substring(2,5).toCharArray(data2, 3);

    unsigned int nResult1 = 0;
    unsigned int nResult2 = 0;

    for ( int i = 0; i <= strlen(data1); i++ )
    {
        if ( data1[i] >= 'A' && data1[i] <= 'F' )                // chHex값이 'A'(65)~'F'(70) 일때
            nResult1 = nResult1 * 16 + data1[i] - 'A' + 10;
        else if ( data1[i] >= 'a' && data1[i] <= 'f' )                // chHex값이 'a'(97)~'f'(102) 일때
            nResult1 = nResult1 * 16 + data1[i] - 'a' + 10;
        else if ( data1[i] >= '0' && data1[i] <= '9' )            // chHex값이 '0'(48)~'9'(57) 일때
            nResult1 = nResult1 * 16 + data1[i] - '0';
    }
    for ( int i = 0; i <= strlen(data2); i++ )
    {
        if ( data2[i] >= 'A' && data2[i] <= 'F' )                // chHex값이 'A'(65)~'F'(70) 일때
            nResult2 = nResult2 * 16 + data2[i] - 'A' + 10;
        else if ( data2[i] >= 'a' && data2[i] <= 'f' )                // chHex값이 'a'(97)~'f'(102) 일때
            nResult2 = nResult2 * 16 + data2[i] - 'a' + 10;
        else if ( data2[i] >= '0' && data2[i] <= '9' )            // chHex값이 '0'(48)~'9'(57) 일때
            nResult2 = nResult2 * 16 + data2[i] - '0';
    }

    int myint0 = mystring[0].toInt();
    int myint1 = mystring[1].toInt();
    Serial.println("PID sent : "+mystring[0]+" "+"DATA : "+mystring[1]);
    sendPID(nResult1, nResult2);
    /*int myint1 = mystring[0].toInt();
    int myint2 = mystring[1].toInt();
    Serial.println("PID sent : "+String(myint1)+" "+"DATA : "+String(myint2));
    sendPID(myint1, myint2);*/
  }
}
