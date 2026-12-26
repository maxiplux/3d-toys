// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
#pragma once
#include <string>
#include <map>
#include <cstdio>
#include <cstdint>
typedef std::string String;
#define OUTPUT 1
#define HIGH 1
#define LOW 0
extern unsigned long now_ms; extern std::map<int,int> pin;
inline unsigned long millis(){return now_ms;} inline void delay(int d){now_ms+=d;}
inline void pinMode(int,int){} inline void digitalWrite(int p,int v){pin[p]=v?255:0;} inline void analogWrite(int p,int v){pin[p]=v;}
struct BLEServer; struct BLEServerCallbacks{virtual void onConnect(BLEServer*){} virtual void onDisconnect(BLEServer*){} };
struct BLECharacteristic; struct BLECharacteristicCallbacks{virtual void onWrite(BLECharacteristic*){} };
struct BLE2902{};
struct BLECharacteristic{enum{PROPERTY_WRITE=1,PROPERTY_WRITE_NR=2,PROPERTY_NOTIFY=4};String v;BLECharacteristicCallbacks*cb=nullptr;String getValue(){return v;}void setCallbacks(BLECharacteristicCallbacks*c){cb=c;}void addDescriptor(BLE2902*){}};
extern BLECharacteristic*rxc; extern BLEServerCallbacks*scb; extern int adv;
struct BLEService{BLECharacteristic*createCharacteristic(const char*u,int p){auto c=new BLECharacteristic;if(p&1)rxc=c;return c;}void start(){}};
struct BLEServer{void setCallbacks(BLEServerCallbacks*c){scb=c;}BLEService*createService(const char*){return new BLEService;}};
struct BLEAdvertising{void addServiceUUID(const char*){}void setScanResponse(bool){}};
struct BLEDevice{static void init(const char*){}static BLEServer*createServer(){return new BLEServer;}static BLEAdvertising*getAdvertising(){return new BLEAdvertising;}static void startAdvertising(){adv++;}};
