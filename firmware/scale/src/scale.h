#pragma once
#include "settings.h"
#include <cmath>
#include <algorithm>
// Nominal slope from design/params.yaml (bridge excitation = HX711 AVDD, so excitation cancels).
// Calibration accepts 0.7-1.3x nominal; change mv_v/cell_g in params.yaml, not literals here.
constexpr double BC_CODES_PER_G = double(1L<<BC_BITS)*BC_GAIN*BC_MV_V/1000.0/BC_CELL_G;
constexpr double BC_SLOPE_MIN = 0.7*BC_CODES_PER_G, BC_SLOPE_MAX = 1.3*BC_CODES_PER_G;
struct Scale {
  double codes[BC_WINDOW]={}, zero=0, slope=0, piece=0, mean=0;
  bool tared=false, verified=false;
  double baseline=0;
  bool overload() const {
    return slope && ((mean-baseline)/slope>BC_CAPACITY_G || grams()>BC_CAPACITY_G);
  }
  bool verify(){
    verified=stable() && slope && std::abs(grams()-BC_VERIFY_G)<=BC_TOLERANCE_G;
    return verified;
  }
  int index=0, filled=0;
  void resetWindow(){filled=index=0;}
  bool add(long value){
    if(value<=-8388608 || value>=8388607){resetWindow();return false;}
    codes[index]=value;
    index=(index+1)%BC_WINDOW;
    if(filled<BC_WINDOW) ++filled;
    return true;
  }
  bool stable(){
    if(filled<BC_WINDOW) return false;
    double sum=0;
    for(double c:codes) sum+=c;
    mean=sum/BC_WINDOW;
    auto mm=std::minmax_element(codes,codes+BC_WINDOW);
    return *mm.second-*mm.first <= BC_SPAN_G*(slope?slope:BC_CODES_PER_G);
  }
  double grams() const{return slope?(mean-zero)/slope:0;}
  bool tare(){
    if(!stable() || overload()) return false;
    if(tared && (!verified || std::abs((mean-baseline)/slope)>BC_TOLERANCE_G)) return false;
    if(!tared) baseline=mean;
    zero=mean; piece=0; tared=true;
    return true;
  }
  bool calibrate(){
    if(!stable() || !tared || slope) return false;
    double gain=(mean-zero)/BC_CAL_G;
    if(gain<BC_SLOPE_MIN || gain>BC_SLOPE_MAX) return false;
    slope=gain; piece=0; return true;
  }
  bool teach(){
    piece=0;
    if(!stable() || !tared || !verified || overload() ||
       grams()<BC_MIN_G*BC_SAMPLE) return false;
    piece=grams()/BC_SAMPLE;
    return true;
  }
  int count(){
    if(!stable() || !piece || !verified || overload() || grams()<-0.5) return -1;
    return std::lround(std::max(0.0,grams())/piece);
  }
};
inline bool selfTest(){
  Scale a;
  for(int i=0;i<BC_WINDOW;i++) a.add(500);
  if(!a.tare()) return false;
  for(int i=0;i<BC_WINDOW;i++) a.add(215500);
  if(!a.calibrate()) return false;
  for(int i=0;i<BC_WINDOW;i++) a.add(430500);
  if(!a.verify()) return false;
  for(int i=0;i<BC_WINDOW;i++) a.add(22000);
  if(!a.teach()) return false;
  for(int i=0;i<BC_WINDOW;i++) a.add(86500);
  return a.count()==100;
}
