from ions import *
from scipy.signal import find_peaks
beat=60/130.
times,d,low,mid,hi,vol=F
ref=.218
def when(n):return ref+n*beat
def onset(n,win=.073):
 t=when(n)
 # onsets from the source spectrogram, a light prior on the nearest 130 BPM grid point
 m=(times>t-win)&(times<t+win);i=np.argmax(d[m]*np.exp(-.26*((times[m]-t)/win)**2))
 return float(times[m][i]),float(d[m][i]),float(low[m][i]),float(hi[m][i])
if __name__=='__main__':
 for start,end in [(0,17),(64,83),(124,155),(192,224),(256,292),(308,323),(384,407),(434,447)]:
  print(' '.join('%d=%.3f|%.1f/%d'%(n,onset(n)[0],onset(n)[1],round(9*onset(n)[2])) for n in range(start,end)))
