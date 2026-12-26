// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
// Bluetooth toy car: ESP32-WROOM-32 + DRV8833 + two TT motors.
// Phone app: Bluefruit Connect (iPhone and Android) > Controller > Control Pad.
// Arduino IDE: board "ESP32 Dev Module", "esp32 by Espressif" package version 3.x.
#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLEUtils.h>
#include <BLE2902.h>

const char* CAR_NAME = "ToyCar-1";   // give each car its own name
const int SPEED      = 170;          // 0 to 255, lower is slower
const int TURN_SPEED = 140;
const bool FLIP_LEFT  = false;       // true if that wheel runs backwards
const bool FLIP_RIGHT = false;
const unsigned long MAX_RUN_MS = 2000;  // stop after 2 s on one button; press again to go on

const int IN1 = 25, IN2 = 26;        // left motor  (OUT1, OUT2)
const int IN3 = 27, IN4 = 33;        // right motor (OUT3, OUT4)
const int WAKE = 32;                 // driver pin EEP (sleep when low)

// Nordic UART service, which the app looks for
#define UART_SERVICE "6E400001-B5A3-F393-E0A9-E50E24DCCA9E"
#define UART_RX      "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
#define UART_TX      "6E400003-B5A3-F393-E0A9-E50E24DCCA9E"

volatile char held = 0;              // '5' up, '6' down, '7' left, '8' right
volatile unsigned long heldSince = 0;
volatile bool restartAdvertising = false;

void motor(int a, int b, int speed, bool flip) {
  if (flip) speed = -speed;
  analogWrite(a, speed > 0 ? speed : 0);
  analogWrite(b, speed < 0 ? -speed : 0);
}

void drive(int left, int right) {
  digitalWrite(WAKE, (left || right) ? HIGH : LOW);
  motor(IN1, IN2, left, FLIP_LEFT);
  motor(IN3, IN4, right, FLIP_RIGHT);
}

class Connection : public BLEServerCallbacks {
  void onDisconnect(BLEServer*) override {
    held = 0;                        // lost the phone: stop
    restartAdvertising = true;
  }
};

class Buttons : public BLECharacteristicCallbacks {
  void onWrite(BLECharacteristic* c) override {
    auto v = c->getValue();          // "!B", button, '1' or '0', checksum
    if (v.length() < 5 || v[0] != '!' || v[1] != 'B') return;
    uint8_t sum = 0;
    for (int i = 0; i < 4; i++) sum += (uint8_t)v[i];
    if ((uint8_t)~sum != (uint8_t)v[4]) return;
    char button = v[2];
    if (button < '5' || button > '8') return;
    if (v[3] == '1') { heldSince = millis(); held = button; }
    else if (held == button) held = 0;
  }
};

void setup() {
  pinMode(WAKE, OUTPUT);
  pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  drive(0, 0);

  BLEDevice::init(CAR_NAME);
  BLEServer* server = BLEDevice::createServer();
  server->setCallbacks(new Connection());
  BLEService* uart = server->createService(UART_SERVICE);
  BLECharacteristic* rx = uart->createCharacteristic(
      UART_RX, BLECharacteristic::PROPERTY_WRITE | BLECharacteristic::PROPERTY_WRITE_NR);
  rx->setCallbacks(new Buttons());
  BLECharacteristic* tx = uart->createCharacteristic(UART_TX, BLECharacteristic::PROPERTY_NOTIFY);
  tx->addDescriptor(new BLE2902());
  uart->start();
  BLEAdvertising* adv = BLEDevice::getAdvertising();
  adv->addServiceUUID(UART_SERVICE);
  adv->setScanResponse(true);
  BLEDevice::startAdvertising();
}

void loop() {
  if (held && millis() - heldSince > MAX_RUN_MS) held = 0;
  switch (held) {
    case '5': drive(SPEED, SPEED); break;
    case '6': drive(-SPEED, -SPEED); break;
    case '7': drive(-TURN_SPEED, TURN_SPEED); break;
    case '8': drive(TURN_SPEED, -TURN_SPEED); break;
    default:  drive(0, 0);
  }
  if (restartAdvertising) { restartAdvertising = false; delay(300); BLEDevice::startAdvertising(); }
  delay(15);
}
