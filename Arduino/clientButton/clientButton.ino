// Created on Tue Jun 25 2024 10:23

// @author: J. Cabrera-Moreno
// Postdoctoral Fellow
// Evolutionary Cognition Group
// Institue for Evolutionary Anthropology
// University of Zurich

// Description:
//   The following code pairs the ArtduinoUNO with a RaspberryPi
//   through a HC05 module (Bluetooth Module).
//   The Arduino will act as a client sending information about 
//   the state of a button. That will eventually trigger a pump
//   on the server side.

#include <SoftwareSerial.h>

// Define software serial pins for Bluetooth communication
SoftwareSerial btSerial(10, 11); // RX, TX

// Buffer strings for serial communication
String serialBuffer, btSerialBuffer;

// Define the button/LED pins
const int buttonPin = 9;
int buttonState = 0;
int LEDpin = 2;
int LEDbltState = 3;
bool successfulConnection = false;
bool ongoingReward = false;

void setup() {
  // Initialize the button/LED pin as an input
  pinMode(buttonPin, INPUT);
  pinMode(LEDpin, OUTPUT);
  pinMode(LEDbltState, OUTPUT);

  // Initialize the hardware serial communication
  Serial.begin(9600);

  // Just for debugging purposes uncomment the following lines
  // Wait for serial to be ready
  //while (!Serial) {
  //  ; // wait for serial port to connect. Needed for native USB
  //}
  
  // Debugging prints
  Serial.println("=====");
  Serial.println("Start serial communication");

  // Initialize the Bluetooth serial communication
  btSerial.begin(115200);
  Serial.println("Bluetooth serial initialized");
}

void loop() {
  // Turn ON LED
  digitalWrite(LEDpin, HIGH);

  // Wait for messages coming from the Raspberry Pi to begin the code
  while (!successfulConnection){
    if (btSerial.available()) {
      String incomingMessage = btSerial.readStringUntil('\n');
      if (incomingMessage == "hello") {
        Serial.println("Connection with RPi established!");
        Serial.println("=====");
        successfulConnection = true;

        // Turn on LED to confirm that the blt connection between the two devices is successful
        digitalWrite(LEDbltState, HIGH);
      }
    }
  }

  // Read the state of the button
  buttonState = digitalRead(buttonPin);
  // If the button is pressed
  if (buttonState) {
    // Print the button state to the serial monitor
    Serial.println("Button ON");

    // Send a message to the Raspberry Pi via Bluetooth
    btSerial.println("Button pressed");
    ongoingReward = true;


    // Wait until release message is received from RPi
    while (ongoingReward) {
      if (btSerial.available()) {
        String incomingMessage = btSerial.readStringUntil('\n');
        if (incomingMessage == "released") {
          Serial.println("Pump OFF");
          btSerial.println("ack");
          ongoingReward = false;
        }
      }
    }

    // Do not let the loop end until the button is released
    while (buttonState){
      // Read the state of the button
      buttonState = digitalRead(buttonPin);
      delay(1);
    }
  }
}
