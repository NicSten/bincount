#undef NDEBUG  // tests are asserts with side effects; never compile them out
#include "../src/scale.h"
#include <cassert>
#include "../src/adc.h"
struct Fake {
  int clocks=0; bool stuck=false;
  bool data(){return !stuck && (clocks==1 || clocks==24 || clocks==25);}
  void clock(bool hi){clocks+=hi;}
};
int main(){
  Fake bus; long raw;
  assert(readFrame(bus,raw) && raw==-8388607 && bus.clocks==25);
  assert(!readFrame(bus,raw));
  bus.stuck=true; assert(!readFrame(bus,raw));
  assert(selfTest());
  Scale s;
  auto fill=[&](long g){for(int i=0;i<BC_WINDOW;i++) s.add(g*215);};
  assert(!s.tare() && !s.teach());
  fill(0);assert(s.tare() && !s.calibrate());
  fill(-1000);assert(!s.calibrate());
  fill(800);assert(s.calibrate());
  fill(2000);assert(!s.verify() && !s.teach());
  s=Scale();fill(0);assert(s.tare());
  fill(1000);assert(s.calibrate());
  fill(1600);assert(!s.verify() && !s.teach());
  fill(2000);assert(s.verify());
  fill(4000);assert(!s.tare());
  fill(6000);assert(s.count()==-1 && s.overload());
  fill(49);assert(!s.teach());
  fill(50);assert(s.teach());
  fill(5000);assert(s.count()==2500);
  fill(5001);assert(s.count()==-1 && !s.tare());
  fill(-1);assert(s.count()==-1);
  fill(10);s.add(10000);assert(s.count()==-1);
  assert(!s.add(8388607) && s.count()==-1);
  fill(0);assert(s.tare() && s.count()==-1);
  // slope window follows params.yaml: nominal 214.75 codes/g, accept 0.7-1.3x
  static_assert(BC_CODES_PER_G>214 && BC_CODES_PER_G<215.5,"nominal slope");
  s=Scale();fill(0);assert(s.tare());
  fill(1310);assert(!s.calibrate()); // 281.7 codes/g = 1.31x nominal
  fill(1295);assert(s.calibrate());  // 278.4 codes/g = 1.296x nominal
}
