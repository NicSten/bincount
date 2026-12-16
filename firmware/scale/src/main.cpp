#include <Arduino.h>
#include <Wire.h>
#include <HX711.h>
#include <Adafruit_SSD1306.h>
#include "pins.h"
#include "scale.h"
HX711 adc;
Adafruit_SSD1306 oled(128,64,&Wire,-1);
Scale scale;
const int keys[]={BC_TARE,BC_SAMPLE_PIN,BC_CAL};
unsigned long lastRead;
void show(const char* state, bool weight=false){
  oled.clearDisplay();
  oled.setCursor(0,0);
  oled.setTextSize(1);
  oled.println(state);
  if(weight){
    oled.setTextSize(2);
    oled.print(scale.grams(),1); oled.println("g");
    int pcs=scale.count();
    if(pcs>=0){oled.print(pcs);oled.print(" pcs");}
  }
  oled.display();
}
void setup(){
  Serial.begin(115200);
  bool ok=selfTest();
  Serial.println(ok?"SELF PASS":"SELF FAIL");
  if(!ok) for(;;) delay(500);
  for(int pin:keys) pinMode(pin,INPUT_PULLUP);
  Wire.begin(BC_SDA_PIN,BC_SCL_PIN);
  Wire.beginTransmission(0x3c);
  if(Wire.endTransmission() || !oled.begin(SSD1306_SWITCHCAPVCC,0x3c,true,false)){
    Serial.println("OLED FAIL"); for(;;) delay(500);
  }
  oled.setTextColor(SSD1306_WHITE);
  adc.begin(BC_DATA_PIN,BC_CLOCK_PIN);
  show("Waiting for ADC");
  lastRead=millis();
}
void loop(){
  static int held=0;
  if(!adc.is_ready()){
    if(millis()-lastRead>600){
      scale=Scale(); show("ADC FAULT"); lastRead=millis();
    }
    delay(2); return;
  }
  long raw=adc.read();
  lastRead=millis();
  Serial.println(raw);
  if(!scale.add(raw)){scale=Scale();show("ADC LIMIT");return;}
  int mask=0;
  for(int i=0;i<3;i++) if(!digitalRead(keys[i])) mask|=1<<i;
  int key=held?0:mask;
  held=mask;
  if(!scale.stable()){show("Settling");return;}
  if(scale.grams()>BC_CAPACITY_G){show("OVER 5 kg");return;}
  if(key){
    bool ok=key==1?scale.tare():key==2?scale.teach():key==4&&scale.calibrate();
    if(!ok){show("Rejected - retry");delay(600);scale.resetWindow();return;}
  }
  if(!scale.tared) show("Empty tray: TARE");
  else if(!scale.slope) show("Add 1 kg: CAL");
  else show(scale.piece?"Estimated count":"Teach 25: SAMPLE",true);
}
