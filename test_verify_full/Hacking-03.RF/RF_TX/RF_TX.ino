#include <VirtualWire.h>

const int TX_DIO_Pin = 3; 

void setup()
{
    Serial.begin(9600);
    Serial.println("Ready to TX:");
    vw_set_tx_pin(TX_DIO_Pin);
    vw_setup(2000);
}

void loop()
{
    Serial.println("TX:Hacker Board"); 
    send("Hacker");
    delay(1000);
}

void send (char *message)
{
    vw_send((uint8_t *)message, strlen(message));
    vw_wait_tx();
}