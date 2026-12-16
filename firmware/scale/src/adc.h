#pragma once
// Called only when DOUT is low. Caller protects the transaction from preemption.
template<class Pins> bool readFrame(Pins &io,long &raw){
  if(io.data()) return false;
  long bits=0;
  for(int i=0;i<24;++i){
    io.clock(true);
    bits=bits*2+io.data();
    io.clock(false);
  }
  io.clock(true); // select channel A at gain 128
  io.clock(false);
  raw=bits>=8388608 ? bits-16777216 : bits;
  return io.data(); // must release DOUT for next conversion
}
