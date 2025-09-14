// Assign each LED to a digital pin number on the Arduino
// "const int" means the value cannot change during the program
const int LED_HAPPY = 2;       // LED for "HAPPY" emotion connected to pin 2
const int LED_NEUTRAL = 3;     // LED for "NEUTRAL" emotion connected to pin 3
const int LED_SAD = 4;         // LED for "SAD" emotion connected to pin 4
const int LED_SURPRISE = 5;    // LED for "SURPRISE" emotion connected to pin 5

// A variable to store incoming text from the computer (from Serial Monitor or Python program)
String incoming = "";

// The setup() function runs **once** when the Arduino starts/reset
void setup() {
  // Tell Arduino that each pin will be used as an OUTPUT (to control LEDs)
  pinMode(LED_HAPPY, OUTPUT);
  pinMode(LED_NEUTRAL, OUTPUT);
  pinMode(LED_SAD, OUTPUT);
  pinMode(LED_SURPRISE, OUTPUT);

  // Start serial communication between Arduino and computer at 9600 baud (bits per second)
  // Both Arduino and the computer must use the same baud rate to communicate correctly
  Serial.begin(9600);
}

// The loop() function runs over and over again after setup()
void loop() {
  // Check if there is any data available from the computer (Serial input)
  if (Serial.available() > 0) {
    // Read one character at a time from the Serial buffer
    char c = Serial.read();

    // If the character is a newline ('\n'), it means the full message has been sent
    if (c == '\n') {
      // Remove any unwanted spaces or hidden characters from the message
      incoming.trim();

      // First, turn OFF all LEDs (so only the correct one will light up)
      digitalWrite(LED_HAPPY, LOW);
      digitalWrite(LED_NEUTRAL, LOW);
      digitalWrite(LED_SAD, LOW);
      digitalWrite(LED_SURPRISE, LOW);

      // Compare the message with each possible emotion
      // and turn ON the correct LED
      if (incoming == "HAPPY") {
        digitalWrite(LED_HAPPY, HIGH);     // Turn ON "HAPPY" LED
      } else if (incoming == "NEUTRAL") {
        digitalWrite(LED_NEUTRAL, HIGH);   // Turn ON "NEUTRAL" LED
      } else if (incoming == "SAD") {
        digitalWrite(LED_SAD, HIGH);       // Turn ON "SAD" LED
      } else if (incoming == "SURPRISE") {
        digitalWrite(LED_SURPRISE, HIGH);  // Turn ON "SURPRISE" LED
      }

      // Clear the message string so it's ready for the next one
      incoming = "";
    } else {
      // If the character is not newline, add it to the message
      incoming += c;
    }
  }
}
