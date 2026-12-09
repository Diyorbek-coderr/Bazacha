import sys; sys.path.insert(0, "/tmp/claude-0/s/252544754133/scratchpad/w2")
import subprocess, numpy as np, wave, sys, os
SR = 48000
S = '/tmp/claude-0/s/252544754133/scratchpad/sfx_dl/sfx/'
UP = '/root/.claude/uploads/ae437e73-19a8-5c80-b650-70ffc7a8b845/'
HERE = os.path.dirname(os.path.abspath(__file__))
from warp import maps
FWD, INV, TOTAL = maps('3')

def load(p, af=None, ss=0, t=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss: cmd += ['-ss', str(ss)]
    cmd += ['-i', p]
    if t: cmd += ['-t', str(t)]
    if af: cmd += ['-af', af]
    cmd += ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()

def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
n = int(TOTAL * SR)
out = np.zeros((n, 2), np.float32)

v = load(os.path.join(HERE, 'aud/e3.mp3'))
v *= 10 ** (-17 / 20) / rms(v[np.abs(v).mean(1) > .01])
out[:len(v)] += v[:n]

import sys; sys.path.insert(0, "/tmp/claude-0/s/252544754133/scratchpad/w2")
import glob
from scipy.ndimage import uniform_filter1d
mus = glob.glob(UP + '3ce299cb-*')[0]
m = load(mus, af='equalizer=f=1800:t=q:w=1.2:g=-5,equalizer=f=250:t=q:w=1:g=-2', ss=30, t=TOTAL)[:n]
m *= 10 ** (-17 / 20) / rms(m)
# ducking: nutqda -10 dB, pauzada -5 dB, oxirida -2 dB
env = uniform_filter1d(np.abs(v[:, 0]), 2400)
sp = (env > .015).astype(np.float32)
sp = uniform_filter1d(sp, int(SR * .3))
spf = np.zeros(n, np.float32); spf[:len(sp)] = sp[:n]
db = -10 * np.clip(spf, 0, 1) + -5 * (1 - np.clip(spf, 0, 1))
tt = np.arange(n) / SR
db = np.where(tt > INV(28.7), np.minimum(-2, db + (tt - INV(28.7)) * 6), db)
g = 10 ** (db / 20) * np.clip(tt / .4, 0, 1) * np.clip((TOTAL - tt) / 1.0, 0, 1)
out[:len(m)] += m * g[:len(m), None]

def sfx(t, name, gain, align='onset'):
    t = INV(t); x = load(S + name)
    if len(x) == 0: print('MISSING', name); return
    x = x / (np.abs(x).max() + 1e-9) * gain
    if align == 'onset':
        idx = np.argmax(np.abs(x).max(1) > np.abs(x).max() * .05); s = int(t * SR) - idx
    elif align == 'end':
        s = int(t * SR) - len(x)
    else:  # peak
        s = int(t * SR) - int(np.argmax(np.abs(x).max(1)))
    if s < 0: x = x[-s:]; s = 0
    e = min(n, s + len(x)); out[s:e] += x[:e - s]

Y, Z = 'Yangi/', 'ЗВУКИ/'
L = [
(0.05,Y + 'minimal-pop-click-ui-3-198303.mp3',.10),(0.28,Y + 'minimal-pop-click-ui-3-198303.mp3',.07),(0.35,Y+'Ni Sound - Soft UI - Short Swipe High.wav',.13),(0.4,Y+'ES_Micro, Ticks - Epidemic Sound.mp3',.06),
(1.9,Y+'Click 01.mp3',.07),(3.13,Y+'Impact_sound_design_hit_chime_resonant_hit_chime_accent_tinkle_fast.mp3',.14,'peak'),(3.2,Y+'confirm-tap-394001.mp3',.10),(3.5,Z+'zoom 1.wav',.15),
(5.9,Z+'slide 3.wav',.16),(6.06,Y+'Click 03.mp3',.08),(6.9,Y+'Click 01.mp3',.07),(7.4,Y+'DATA 2 (7).wav',.08),(8.8,Y+'confirm-tap-394001.mp3',.12),
(9.55,Z+'slide 5.wav',.16),(9.93,Y+'Counter.wav',.09),(10.6,Y+'jug-pop-1-186886.mp3',.08),(12.0,Z+'simple whoosh 1.wav',.15),
(13.0,Y + 'minimal-pop-click-ui-3-198303.mp3',.10),(13.14,Y + 'minimal-pop-click-ui-3-198303.mp3',.09),(13.28,Y + 'minimal-pop-click-ui-3-198303.mp3',.09),(14.25,Z+'slide 7.wav',.15),(14.5,'pop.mp3',.08),(15.81,Y+'Click 03.mp3',.08),
(17.0,Z+'zoom 2.wav',.16),(18.1,Y+'bounce 1.MP3',.09),(20.1,'swish.mp3',.08),(20.6,Y+'glass-macos-sound-fx-glass.wav',.10),
(21.46,Y+'jug-pop-1-186886.mp3',.09),(21.62,Y+'jug-pop-3-186888.mp3',.09),(21.78,Y+'jug-pop-1-186886.mp3',.09),(21.94,Y+'jug-pop-3-186888.mp3',.09),
(23.45,Z+'slide 9.wav',.15),(24.75,'sounds/Impact1.wav',.12),(25.6,Y+'Click 05.mp3',.08),(25.95,Y+'Click 05.mp3',.08),(26.3,Y+'Click 05.mp3',.08),(26.65,Y+'Click 05.mp3',.08),
(27.4,Z+'slide 3.wav',.15),(27.74,Y+'sample_input_typing01_kofi_by_miraclei-363634.mp3',.18),(28.2,Y+'message-envoye-iphone-apple-391098.mp3',.18),
(28.7,Y+'Ni Sound - Cute Interface -  Clinking Chimes Notification.wav',.11),(29.0,Z+'long whoosh 1.wav',.15),
]
for it in L: sfx(*it)

pk = np.abs(out).max(); out *= min(1, .97 / pk)
with wave.open(os.path.join(HERE, 'mix3.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok', pk)
