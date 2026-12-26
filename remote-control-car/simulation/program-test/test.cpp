// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
#include "mock.h"
unsigned long now_ms=1000;std::map<int,int> pin;BLECharacteristic*rxc;BLEServerCallbacks*scb;int adv=0;
#include "toy_car.ino"
int fails=0;
// Same truth table as the DRV8833 and this board's nets: 25/26 -> left motor, 27/33 -> right motor, 32 -> SLEEP
int L(){return pin[32]?pin[25]-pin[26]:0;} int R(){return pin[32]?pin[27]-pin[33]:0;}
void send(char b,char s,bool bad=false){String v="!B";v+=b;v+=s;uint8_t c=0;for(char x:v)c+=(uint8_t)x;c=~c;if(bad)c^=1;v+=(char)c;rxc->v=v;rxc->cb->onWrite(rxc);}
void run(int ms){unsigned long e=now_ms+ms;while(now_ms<e)loop();}
void ck(const char*n,bool ok){printf("%s  %s  (left %d, right %d)\n",ok?"PASS":"FAIL",n,L(),R());if(!ok)fails++;}
int main(){setup();run(50);ck("stopped after power-on",!L()&&!R()&&!pin[32]);
send('5','1');run(50);ck("up: both forward",L()>0&&R()>0);send('5','0');run(50);ck("release: stop",!L()&&!R());
send('6','1');run(50);ck("down: both backward",L()<0&&R()<0);send('6','0');run(50);ck("release: stop",!L()&&!R());
send('7','1');run(50);ck("left: left back, right forward",L()<0&&R()>0);send('7','0');run(50);
send('8','1');run(50);ck("right: left forward, right back",L()>0&&R()<0);send('8','0');run(50);
send('5','1');run(1900);ck("held 1.9 s: still driving",L()>0);run(200);ck("held 2.1 s: stopped by itself",!L()&&!R());send('5','0');run(50);
send('5','1',true);run(50);ck("damaged message: ignored",!L()&&!R());
send('1','1');run(50);ck("other app buttons: ignored",!L()&&!R());
send('5','1');run(50);send('8','1');run(50);send('5','0');run(50);ck("second button wins, old release ignored",L()>0&&R()<0);
int a=adv;scb->onDisconnect(nullptr);run(400);ck("phone lost: stop",!L()&&!R());ck("phone lost: can reconnect",adv==a+1);
rxc->v="!B";rxc->cb->onWrite(rxc);run(30);ck("short message: ignored",!L()&&!R());
bool both=false;for(char b:{'5','6','7','8'}){send(b,'1');run(30);both|=(pin[25]&&pin[26])||(pin[27]&&pin[33]);send(b,'0');run(30);}ck("never drives both inputs of a motor",!both);
printf("%d failed\n",fails);return fails;}
