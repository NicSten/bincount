"""Reproduce a teach-and-fill cycle and two seeded populations."""
import sys, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'tools'))
from params import P, ROOT
s=P['scale']
rng=np.random.default_rng(s['seed'])
n,m,w=s['count'],s['sample'],s['window']
fs=2**(s['bits']-1)
k=fs*2*s['gain']*s['mv_v']/1000/s['cell_g']
noise=s['noise_nv']*1e-9*fs*2*s['gain']/s['excitation']
def read(mass,width=w):
    raw=(mass[...,None]+s["dead_g"])*k+rng.normal(0,noise,(*mass.shape,width))
    codes=np.clip(raw.round(),-fs,fs-1)
    return codes.mean(-1),np.ptp(codes,axis=-1)/k
def trial(cv,size):
    pieces=rng.normal(s['nominal_g'],cv*s['nominal_g'],(size,n))
    zero,teach,total=np.zeros(size),pieces[:,:m].sum(1),pieces.sum(1)
    (z,a,b),spread=read(np.stack((zero,teach,total)))
    valid=(spread<=s['span_g']).all(0)
    count=np.floor((b-z)*m/(a-z)+0.5)
    return np.mean(valid & (count==n)),np.mean(~valid),np.percentile(abs(count-n),95)
if __name__=='__main__':
    print('CV,exact_fraction,unstable_fraction,p95_absolute_error_pcs')
    for cv in [s['cv'],0.02,0.05]:
        stats=trial(cv,s['trials'])
        print(cv,*stats,sep=',')
        if cv==s['cv']: assert stats[0]>=s['exact_min']
    frames=[]
    def label(x,y,string,size,color='#ecf5f6'):
        d.text((x,y),string,font=ImageFont.truetype('DejaVuSans-Bold.ttf',size),fill=color)
    history=[]
    for t in range(80):
        q=0 if t<15 else m if t<34 else min(n,m+(t-33)*3)
        values,_=read(np.array(float(q*s["nominal_g"])),1)
        history.append(values)
        stable=len(history)>=w and np.ptp(history[-w:])<s['span_g']*k
        if t==12: zero=np.mean(history[-w:])
        if t==30: unit=(np.mean(history[-w:])-zero)/m
        im=Image.new('RGB',(720,400),'#101f2c')
        d=ImageDraw.Draw(im)
        label(30,20,'BINCOUNT    /    01',17,'#6ae4c3')
        label(472,20,'SIMULATED   •   10 Hz',15)
        d.rounded_rectangle((28,72,346,375),25,'#81959e')
        d.rounded_rectangle((38,82,336,365),17,'#d9e4e6')
        for j in range(q):
            x,y=56+j%10*29,100+j//10*27
            d.regular_polygon((x,y,12),6,fill='#466177')
            d.ellipse((x-5,y-5,x+5,y+5),'#c7d5da')
        title='Tare empty tray' if t<15 else 'Teach 25 washers' if t<34 else 'Fill from same lot'
        label(380,80,title,25)
        label(378,139,str(round((np.mean(history[-w:])-zero)/unit)) if stable and t>=30 else '—',75,'#6ae4c3')
        label(570,187,'PCS',19)
        label(380,248,f'{(np.mean(history[-w:])-zero)/k:.1f} g' if t>=12 else 'Zeroing',27)
        label(380,316,'STABLE' if stable else 'SETTLING',16,'#ffbd62')
        d.rectangle((380,350,380+int(300*(t+1)/80),354),'#6ae4c3')
        if '--quick' not in sys.argv or t%2==0: frames.append(im)
    frames[0].save(ROOT/'assets/demo.gif',save_all=True,append_images=frames[1:],duration=8000//len(frames),loop=0)
