import mido, random, sys
random.seed(7)
TPB=480; BPM=int(sys.argv[3]) if len(sys.argv)>3 else 74
style=sys.argv[1]; out=sys.argv[2]
# D major, gentle progression (voicings as MIDI notes)
PROG=[ [50,57,61,64,66], [47,54,57,62,66], [43,50,54,59,62], [45,52,57,61,64],   # Dmaj7(9) Bm7 Gmaj7 A(add)
       [50,57,61,64,69], [42,49,54,57,61], [43,50,55,59,64], [45,52,57,59,64] ]  # D, F#m7, G(add9), Asus
BARS=int(sys.argv[4]) if len(sys.argv)>4 else 40
mid=mido.MidiFile(ticks_per_beat=TPB)
def track(ch,prog,vol):
    t=mido.MidiTrack(); mid.tracks.append(t)
    t.append(mido.Message('program_change',channel=ch,program=prog,time=0))
    t.append(mido.Message('control_change',channel=ch,control=7,value=vol,time=0))
    t.append(mido.Message('control_change',channel=ch,control=91,value=70,time=0))  # reverb
    return t
def write(t,ch,events):
    # events: (start_tick, dur_tick, note, vel)
    ev=[]
    for s,d,n,v in events:
        ev.append((s,1,n,v)); ev.append((s+d,0,n,0))
    ev.sort(key=lambda e:(e[0],e[1]))
    now=0
    for tick,on,n,v in ev:
        t.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=n,velocity=v,time=tick-now)); now=tick
meta=mido.MidiTrack(); mid.tracks.append(meta); meta.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM),time=0))
BAR=TPB*4
pad=[];bass=[];main=[]
for b in range(BARS):
    ch=PROG[b%8]; s=b*BAR
    pad += [(s,BAR,n+12,38) for n in ch[1:4]]
    bass.append((s,BAR-60,ch[0]-12,52))
    if style=='piano':
        pat=[0,2,1,3,4,3,2,1]
        for i,k in enumerate(pat):
            n=ch[k]+12; v=random.randint(40,54)+(6 if i==0 else 0)
            main.append((s+i*TPB//2,TPB,n,v))
    elif style=='keys':
        for beat in (0,2):
            for n in ch[1:]:
                main.append((s+beat*TPB+random.randint(0,25),TPB*2-40,n+12,random.randint(36,46)))
        if b%2==1: main.append((s+3*TPB+TPB//2,TPB//2,ch[4]+12,34))
    elif style=='pluck':
        pat=[(0,1),(1,2),(1.5,3),(2,4),(3,2),(3.5,3)]
        for beat,k in pat:
            main.append((s+int(beat*TPB),TPB,ch[k]+12,random.randint(42,55)))
progs={'piano':(0,89,32),'keys':(4,89,33),'pluck':(24,88,32)}[style]
write(track(0,progs[0],100),0,main)
write(track(1,progs[1],70),1,pad)
write(track(2,progs[2],80),2,bass)
mid.save(out)
