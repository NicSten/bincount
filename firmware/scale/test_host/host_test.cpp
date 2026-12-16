#include "../src/scale.h"
#include <cassert>
int main(){
  assert(selfTest());
  Scale s;
  auto fill=[&](long g){for(int i=0;i<BC_WINDOW;i++) s.add(g*215);};
  assert(!s.tare() && !s.teach());
  fill(0);assert(s.tare() && !s.calibrate());
  fill(-1000);assert(!s.calibrate());
  fill(1000);assert(s.calibrate());
  fill(49);assert(!s.teach());
  fill(50);assert(s.teach());
  fill(5000);assert(s.count()==2500);
  fill(5001);assert(s.count()==-1 && !s.tare());
  fill(-1);assert(s.count()==-1);
  fill(10);s.add(10000);assert(s.count()==-1);
  assert(!s.add(8388607) && s.count()==-1);
  fill(0);assert(s.tare() && s.count()==-1);
}
