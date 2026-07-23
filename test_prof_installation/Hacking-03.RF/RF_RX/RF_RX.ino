#include <VirtualWire.h>

byte message[VW_MAX_MESSAGE_LEN]; 
const int RX_DIO_Pin = 2; 

void setup()
{
    Serial.begin(9600);
    Serial.println("Ready to receive:");


    vw_set_rx_pin(RX_DIO_Pin);
    vw_setup(2000);
    vw_rx_start();
}

void loop()
{
    byte messageLength = VW_MAX_MESSAGE_LEN;

    if (vw_get_message(message, &messageLength))
    {

        Serial.print("Received: ");

        for (int i = 0; i < messageLength; i++)
        {
            Serial.write(message[i]);
        }

        Serial.println();

        delay(100);
    }
}