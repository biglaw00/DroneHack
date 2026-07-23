#include <WiFi.h>
#include <HardwareSerial.h>

HardwareSerial mySerial(2);

const char* ssid = "ESP32_test";
const char* password = "12312312";

WiFiServer server(80);

String header;

String output2State = "off";
const int output2 = 4;

#define CMD_BUFF_SIZE 30
#define CMD_SIZE 10
#define CMD_VALUE_SIZE 10

int buf_index=0;
char buffer[CMD_BUFF_SIZE];
char command[CMD_SIZE];
int command_index=0;
int value_index=0;
char value[CMD_VALUE_SIZE];
int easyfound=0;
uint8_t ch;

volatile int interruptCounter;
int totalInterruptCounter;
 
hw_timer_t * timer = NULL;
portMUX_TYPE timerMux = portMUX_INITIALIZER_UNLOCKED;
 
void IRAM_ATTR onTimer() {
  portENTER_CRITICAL_ISR(&timerMux);
  interruptCounter++;
  portEXIT_CRITICAL_ISR(&timerMux);
 
}

void setup() {
  Serial.begin(115200);
  mySerial.begin(115200, SERIAL_8N1, 13, 15);

  pinMode(output2, OUTPUT);
  digitalWrite(output2, LOW);

  timer = timerBegin(0, 80, true);
  timerAttachInterrupt(timer, &onTimer, true);
  timerAlarmWrite(timer, 1000000, true);
  timerAlarmEnable(timer);

  Serial.print("Setting AP (Access Point)...");
  WiFi.softAP(ssid, password);

  IPAddress IP = WiFi.softAPIP();
  Serial.print("AP IP adderss: ");
  Serial.println(IP);
  mySerial.print("AP IP adderss: ");
  mySerial.println(IP);
  
  server.begin();

  Serial.println("operator mode pw = 114 111 111 116");
  Serial.print("enter pw : ");
}
int mode_state = 0;
void loop() {
  if(mode_state == 0){
    WiFiClient client = server.available();
    if(client){
      Serial.println("New Client.");
      mySerial.println("New Client.");
      String currentLine = "";
      while(client.connected()){
        if(client.available()){
          char c = client.read();
          Serial.write(c);
          header += c;
          if(c == '\n'){
            if(currentLine.length() == 0){
              client.println("HTTP/1.1 200 OK");
              client.println("Content-type:text/html");
              client.println("Connection: close");
              client.println();
              if(header.indexOf("GET /4/on") >= 0){
                Serial.println("GPIO 4 on");
                mySerial.println("GPIO 4 on");
                output2State = "on";
                digitalWrite(output2, HIGH);
              }else if(header.indexOf("GET /4/off") >= 0){
                Serial.println("GPIO 4 off");
                mySerial.println("GPIO 4 off");
                output2State = "off";
                digitalWrite(output2, LOW);
              }
              client.println("<!DOCTYPE html><html>");
              client.println("<head><meta name=\"viewport\" content=\"width=device-width, inital-scale=1\">");
              client.println("<link rel=\"icon\" href=\"data:,\">");
              client.println("<style>html { font-family: Helvetica; display: inline-block; margin: 0px auto; text-align: center;}");
              client.println(".button { background-color: #4CAF50; border: none; color: white; padding: 16px 40px;");
              client.println("text-decoration: none; font-size: 30px; margin: 2px; cursor: pointer;}");
              client.println(".button2 {background-color: #555555;}</style></head>");
              client.println("<h1>ESP32 Web Server</h1>");
              client.println("<p>GPIO 4 - State " + output2State + "</p>");
              if (output2State=="off") {
                client.println("<p><a href=\"/4/on\"><button class=\"button\">ON</button></a></p>");
              } else {
                client.println("<p><a href=\"/4/off\"><button class=\"button button2\">OFF</button></a></p>");
              }
              client.println("</body></html>");

              client.println();
              break;
            }else {
              currentLine = "";
            }
          }else if(c != '\r'){
            currentLine += c;
          }
        }
      }
      header = "";
      client.stop();
      Serial.println("Client disconnected.");
      Serial.println("");
      mySerial.println("Client disconnected.");
      mySerial.println("");
    }

  }
  else
  {
    String command = Serial.readStringUntil('\n');
    const char* str = command.c_str();;
    char* ptr = strchr(str, '=');    
    ptr = strtok(ptr, "=");
    String mystring[4];
    char* itr = strtok(ptr, " ");
    for(int i=0; i<4; i++)
    {
      mystring[i] = itr;
      itr = strtok(NULL, " "); 
    }
    int myint1 = mystring[0].toInt();
    int myint2 = mystring[1].toInt();
    int myint3 = mystring[2].toInt();
    int myint4 = mystring[3].toInt();
    
    if(strstr(str,"+reboot") != NULL)
    {
      Serial.println("Reboot.....");

      Serial.print("Setting AP (Access Point)...");
      WiFi.softAP(ssid, password);
      IPAddress IP = WiFi.softAPIP();
      Serial.print("AP IP adderss: ");
      Serial.println(IP);

      mode_state = 0;

    }
    else if(strstr(str,"+ssid") != NULL)
    {
      Serial.println(WiFi.softAPSSID());
    }
    else if(strstr(str,"+password") != NULL)
    {
      password = ptr;
      Serial.print("CHANGE PASSWORD : ");
      Serial.println(password);
    }
    else if(strstr(str,"+disconnect") != NULL)
    {
      WiFi.softAPdisconnect();
      Serial.println("AP disconnect");
    }
    else if(strstr(str,"+localip") != NULL)
    {
      IPAddress local_IP(myint1, myint2, myint3, myint4);
      IPAddress gateway(192, 168, 4, 1);
      IPAddress subnet(255, 255, 255, 0);
      Serial.println(WiFi.softAPConfig(local_IP, gateway, subnet) ? "Ready" : "Failed");
      Serial.print("CHANGE LocalIP : ");
      Serial.print(myint1);
      Serial.print(".");
      Serial.print(myint2);
      Serial.print(".");
      Serial.print(myint3);
      Serial.print(".");
      Serial.println(myint4);
    }
  }
  if (interruptCounter > 0 && mode_state == 0) {
 
    portENTER_CRITICAL(&timerMux);
    interruptCounter--;
    portEXIT_CRITICAL(&timerMux);
    if(totalInterruptCounter < 5){
    Serial.print(".");}
    totalInterruptCounter++;
  }

  if(totalInterruptCounter < 5)
  {  
    if(Serial.available()>0){
      String command = Serial.readStringUntil('\n');
      if(command == "root")
      {
        Serial.println("OK administrator mode ON");
        Serial.println("Version : V1.01");
        Serial.print("SSID:");
        Serial.println(ssid);
        Serial.print("PASSWORD:");
        Serial.println(password);
        Serial.println("AP mode in operation.");
        Serial.println("++++++++++++++++++++++++++++++++[Command List]++++++++++++++++++++++++++++++++");
        Serial.println("change SSID : +ssid");
        Serial.println("change IP : +ip");
        Serial.println("disconnect : +disconnect");
        Serial.println("reboot : +reboot");
        mode_state = 1;
      }
    }
    
  }
  else if(totalInterruptCounter > 10)
  {
    
    Serial.println("OK User mode ON");
    Serial.println("Version : V1.01");
    Serial.print("SSID:");
    Serial.println(ssid); 
    Serial.println("-----Hacker Board ESP32 SIGNED MESSAGE-----");
    Serial.println("Hash: SHA1,SHA256");
    Serial.println("ESP32 Hacker Board Squeeze and Wheezy mipsel images for QEMU");
    Serial.println("================================================");
    Serial.println("This directory contains Debian Squeeze and Wheezy armel images for QEMU and");
    Serial.println("the corresponding kernels and initrds:");
    Serial.println("  818379fa126f4801fbfd6825297bd7fb  debian_squeeze_mipsel_standard.qcow2");
    Serial.println("  39a2eda46f8d3ca1cf34e8b13bbae9dd  vmlinux-2.6.32-5-4kc-malta");
    Serial.println("  9d8ce8e757ea04bc9ae7fe2b534ca93a  vmlinux-2.6.32-5-5kc-malta");
    Serial.println("  bc8fc7e011aa50b329a567c3ebc89ac3  debian_wheezy_mipsel_standard.qcow2");
    Serial.println("  6010b10d719e6bb55975ae8e1904daeb  vmlinux-3.2.0-4-4kc-malta");
    Serial.println("  9d450a6ba558a540d9bc2fe83b8e0c93  vmlinux-3.2.0-4-5kc-malta");
    Serial.println("");
    Serial.println("Both images are 25GiB images in QCOW2 format on which a Debian Squeeze or");
    Serial.println("Wheezy Standard system installation has been performed. The other");
    Serial.println("installation options are the following:");
    Serial.println("  - Keyboard:       US");
    Serial.println("  - Locale:         en_US");
    Serial.println("  - Mirror:         ftp.debian.org");
    Serial.println("  - Hostname:       debian-mipsel");
    Serial.println("  - Root password:  114 111 111 116");
    Serial.println("  - User account:   user");
    Serial.println("  - User password:  user");
    Serial.println("To use this image, you need to install QEMU 1.1.0 (or later). Start QEMU");
    Serial.println("with the following arguments for a 32-bit machine:");
    Serial.println("  - qemu-system-mipsel -M malta -kernel vmlinux-2.6.32-5-4kc-malta -hda debian_squeeze_mipsel_standard.qcow2 -append root=/dev/sda1 console=tty0");
    Serial.println("  - qemu-system-mipsel -M malta -kernel vmlinux-3.2.0-4-4kc-malta -hda debian_wheezy_mipsel_standard.qcow2 -append root=/dev/sda1 console=tty0");
    Serial.println("");
    Serial.println("Start QEMU with the following arguments for a 64-bit machine:");
    Serial.println("  - qemu-system-mips64el -M malta -kernel vmlinux-2.6.32-5-5kc-malta -hda debian_squeeze_mipsel_standard.qcow2 -append root=/dev/sda1 console=tty0");
    Serial.println("  - qemu-system-mips64el -M malta -kernel vmlinux-3.2.0-4-5kc-malta -hda debian_wheezy_mipsel_standard.qcow2 -append root=/dev/sda1 console=tty0");
    Serial.println("");
    Serial.println("By default QEMU emulates a machine with 128MiB of RAM. You can use the -m option");
    Serial.println("to increase or decrease the size of the RAM. It is however limited to 256MiB");
    Serial.println("with a 32-bit kernel. With a 64-bit kernel and QEMU >= 1.7, it is possible to");
    Serial.println("use up to 2047MiB of RAM, passing the memory map to the kernel, adding a mem=");
    Serial.println("argument to the append parameters as follow: mem=256m@0x0 mem=XXXm@0x90000000");
    Serial.println("where XXX represents the total memory size minus 256MiB. If you don't want to");
    Serial.println("start QEMU in graphic mode, you can use the -nographic option. The image is");
    Serial.println("configured to display a login prompt on the first serial port (ttys0). If you");
    Serial.println("want to switch the boot messages to the serial port, you need to replace");
    Serial.println("console=tty0 by console=ttyS0");
    Serial.println("");
    Serial.println("-----BEGIN PGP SIGNATURE-----");
    Serial.println("Version: Hacker Board v1.1.15 (ESP32-CAM)");
    Serial.println("");
    Serial.println("iD8DBQFSyvX1w3ao2vG823MRAuAvAJ9yAJ8KLgj/rSzZsjQRIBL+Y3wdNwCcDMSsr");
    Serial.println("k3YVL7Im73M4QLrPgeSGeAqJAhUDBQFSyvX1upx4Bh3djJsBCM7ID/9GTAfLaNHi");
    Serial.println("m0OPdsOkbc+61yTSpYLVu680x2ic0f2sbVIbMtvHqFvgtZzhkAHKqXqAUY7eMPFG");
    Serial.println("UHVuDc4S3Zxo2C9y+Vx3wJi8YfMlKzhjnNwCrhs2iuM7ARDgpPB+cQo7k2XpRvly");
    Serial.println("NGXLplDDFNjvkUO6pbWMUUNDbXnOlu8e3VDRXmcMPvX+hmrWPwAfP6lam4lz83oW");
    Serial.println("HmN2vd8neP5pV0ro7p/NGrtTFcDdTK0yZzSlyIg+Vv2qaFHtuXk4aO+ljCwWaobR");
    Serial.println("u+476lVmyvEaaubjkhbkjNcMGZPuxAcHJFr8012I9N0m7kmXBfinjcZdd8jV8R8h");
    Serial.println("JD4bJPg3cBQ77zMvm/pWfDn9kifZn+mDqlGVugbX4TGnics8E4XvP+yFChv2GBN1");
    Serial.println("2CHgogozrxLNJTYVdNFT5A+zrPk3wHIVhlZ8LHyGm7t3TaBBJgkjC4CuXlSyP/rC");
    Serial.println("0IvUwYzESnGxlhy4GwVMFjSYo+lVvT+wVw9BYWfUXg2yiNJuHzyYRQn+SiJF+EA6");
    Serial.println("HmN2vd8neP5pV0ro7p/NGrtTFcDdTK0yZzSlyIg+Vv2qaFHtuXk4aO+ljCwWaobR");
    Serial.println("qWVBh/cL6jGB2VRbZSTlLVenCTK5Mo+mw2ncMqCcwQZG6zjZ2o2PHSKpPqsW1Ru2");
    Serial.println("YS+ezSHHzL4f0ILErRgRlyRBnu8vonRwNWmhJuPPAGpDQNpfyc0GYnfXGzpsvvRH");    
    Serial.println("TzwPK5tbToQsLgcWTQ1LFiI35gjXOhAGxA==");
    Serial.println("=oWWL");
    Serial.println("-----END PGP SIGNATURE-----");    
  }
}