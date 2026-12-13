#include <IRremote.hpp>
#define IR_PIN 11
int relay1 = 7;
int relay2 = 8;
int relay3 = 9;

int sw1 = 2;
int sw2 = 3;
int sw3 = 4;

bool relay1State = LOW;
bool relay2State = LOW;
bool relay3State = LOW;

bool lastSw1 = HIGH;
bool lastSw2 = HIGH;
bool lastSw3 = HIGH;

#define IR_1 0xFE017F00
#define IR_2 0xFD027F00
#define IR_3 0xFC037F00
#define IR_4 0xFB047F00
#define IR_5 0xFA057F00
#define IR_6 0xF9067F00
#define IR_ALL_OFF 0xEA017F00

void setup() {

  pinMode(relay1, OUTPUT);
  pinMode(relay2, OUTPUT);
  pinMode(relay3, OUTPUT);
  digitalWrite(relay1, LOW);
  digitalWrite(relay2, LOW);
  digitalWrite(relay3, LOW);

  pinMode(sw1, INPUT_PULLUP);
  pinMode(sw2, INPUT_PULLUP);
  pinMode(sw3, INPUT_PULLUP);

  Serial.begin(9600);
  IrReceiver.begin(IR_PIN, ENABLE_LED_FEEDBACK);
 }



 void loop() {



      bool currSw1 = digitalRead(sw1);
      bool currSw2 = digitalRead(sw2);
      bool currSw3 = digitalRead(sw3);


// Relay 1
 if (lastSw1 == HIGH && currSw1 == LOW) {
    relay1State = !relay1State;
    digitalWrite(relay1, relay1State);
    delay(200);
  }
  lastSw1 = currSw1;



// Relay 2
 if (lastSw2 == HIGH && currSw2 == LOW) {
    relay2State = !relay2State;
    digitalWrite(relay2, relay2State);
    delay(200);
  }
  lastSw2 = currSw2;



// Relay 3
 if (lastSw3 == HIGH && currSw3 == LOW) {
    relay3State = !relay3State;
    digitalWrite(relay3, relay3State);
    delay(200);
  }
  lastSw3 = currSw3;



//   ===== GESTURE CONTROL (SERIAL) =====

 if (Serial.available()) {
    char data = Serial.read();

 // Relay 1
  if (data == '1') {
     relay1State = HIGH;
     digitalWrite(relay1, HIGH);
  }
  if (data == '0') {
     relay1State = LOW;
     digitalWrite(relay1, LOW);
  }

 // Relay 2
 if (data == '2') {
     relay2State = HIGH;
     digitalWrite(relay2, HIGH);
 }
   if (data == '3') {
      relay2State = LOW;
      digitalWrite(relay2, LOW);
 }


// Relay 3
 if (data == '4') {
     relay3State = HIGH;
     digitalWrite(relay3, HIGH);
 }
 if (data == '5') {
     relay3State = LOW;
     digitalWrite(relay3, LOW);
   }
 }
 if (IrReceiver.decode()) {

         unsigned long code = IrReceiver.decodedIRData.decodedRawData;

         if (code != 0) { //   ignore zero



 // Relay 1
 if (code == IR_1) {
     relay1State = !relay1State;
     digitalWrite(relay1, relay1State);
   }

 // Relay 2
  if (code == IR_2) {
      relay2State = !relay2State;
      digitalWrite(relay2, relay2State);
    }

// Relay 3
 if (code == IR_3) {
     relay3State = !relay3State;
     digitalWrite(relay3, relay3State);
   }

  // ALL OFF BUTTON
  if (code == IR_ALL_OFF) {
     digitalWrite(relay1, LOW);
     digitalWrite(relay2, LOW);
     digitalWrite(relay3, LOW);

         relay1State = LOW;
         relay2State = LOW;
         relay3State = LOW;
     }
 }

         IrReceiver.resume();
         delay(150); // stability
     }
 }
