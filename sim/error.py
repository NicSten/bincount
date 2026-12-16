from bincount_sim import *
print('codes/g',k,'RMS g per reading',noise/k)
# Sample remains in total, hence shared mass errors cancel partially.
lot=s['cv']*np.sqrt(n*(n/m-1))
adc=noise/k/np.sqrt(w)/s['nominal_g']*np.sqrt(1+(n/m)**2+(n/m-1)**2)
print('RMS pieces, lot and electronics',lot,adc,'combined',np.hypot(lot,adc))
