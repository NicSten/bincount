#include "../src/scale.h"
#include <cstdio>
#include "../src/adc.h"
// Host regression for the bench sketch. Checks count failures and print the failing line,
// so they work with or without NDEBUG (no reliance on assert).
static int g_fail=0, g_pass=0;
#define CHECK(cond) do{ if(cond) ++g_pass; else { ++g_fail; std::printf("FAIL %s:%d  %s\n",__FILE__,__LINE__,#cond);} }while(0)
struct Fake {
  int clocks=0; bool stuck=false;
  bool data(){return !stuck && (clocks==1 || clocks==24 || clocks==25);}
  void clock(bool hi){clocks+=hi;}
};
int main(){
  Fake bus; long raw;
  CHECK(readFrame(bus,raw) && raw==-8388607 && bus.clocks==25);
  CHECK(!readFrame(bus,raw));
  bus.stuck=true; CHECK(!readFrame(bus,raw));
  CHECK(selfTest());
  Scale s;
  auto fill=[&](long g){for(int i=0;i<BC_WINDOW;i++) s.add(g*215);};
  CHECK(!s.tare() && !s.teach());
  fill(0);CHECK(s.tare() && !s.calibrate());
  fill(-1000);CHECK(!s.calibrate());
  fill(800);CHECK(s.calibrate());
  fill(2000);CHECK(!s.verify() && !s.teach());
  s=Scale();fill(0);CHECK(s.tare());
  fill(1000);CHECK(s.calibrate());
  fill(1600);CHECK(!s.verify() && !s.teach());
  fill(2000);CHECK(s.verify());
  fill(4000);CHECK(!s.tare());
  fill(6000);CHECK(s.count()==-1 && s.overload());
  fill(49);CHECK(!s.teach());
  fill(50);CHECK(s.teach());
  fill(5000);CHECK(s.count()==2500);
  fill(5001);CHECK(s.count()==-1 && !s.tare());
  fill(-1);CHECK(s.count()==-1);
  fill(10);s.add(10000);CHECK(s.count()==-1);
  CHECK(!s.add(8388607) && s.count()==-1);
  fill(0);CHECK(s.tare() && s.count()==-1);
  // slope window follows params.yaml: nominal 214.75 codes/g, accept 0.7-1.3x
  static_assert(BC_CODES_PER_G>214 && BC_CODES_PER_G<215.5,"nominal slope");
  s=Scale();fill(0);CHECK(s.tare());
  fill(1310);CHECK(!s.calibrate()); // 281.7 codes/g = 1.31x nominal
  fill(1295);CHECK(s.calibrate());  // 278.4 codes/g = 1.296x nominal
  std::printf("%d checks passed, %d failed\n",g_pass,g_fail);
  return g_fail?1:0;
}
