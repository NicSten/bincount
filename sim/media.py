from bincount_sim import *
import subprocess,matplotlib.pyplot as plt
a=ROOT/'assets'
im=Image.open(a/'demo.gif')
im.seek(im.n_frames-1)
im.convert('RGB').save(a/'frame.png')
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(a/'demo.gif'),'-pix_fmt','yuv420p','-movflags','+faststart',str(a/'demo.mp4')],check=True)
x=np.linspace(0,.05,21)
y=[100*trial(cv,s['trials'])[0] for cv in x]
fig,ax=plt.subplots(figsize=(7,4),layout='constrained')
ax.plot(x*100,y,'o-',color='#13796e')
ax.axhline(95,ls='--',color='#e68129',label='95% target')
ax.set(xlabel='Part mass coefficient of variation (%)',ylabel='Exact batches (%)',title='100 pieces  /  sample of 25  /  10,000 simulated batches per point')
ax.legend()
fig.savefig(a/'accuracy.png',dpi=140)
