import subprocess, numpy as np, wave, sys, os
SR = 48000
S = '/tmp/claude-0/s/252544754133/scratchpad/sfx_dl/sfx/'
UP = '/root/.claude/uploads/ae437e73-19a8-5c80-b650-70ffc7a8b845/'
HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 24.6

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

v = load(os.path.join(HERE, 'aud/v1.mp3'))
v *= 10 ** (-17 / 20) / rms(v[np.abs(v).mean(1) > .01])
out[:len(v)] += v[:n]

import glob
mus = glob.glob(UP + '3ce299cb-*')[0]
m = load(mus, af='equalizer=f=1800:t=q:w=1.2:g=-5,equalizer=f=250:t=q:w=1:g=-2', ss=18, t=TOTAL)[:n]
m *= 10 ** (-17 / 20) / rms(m)
# ducking: nutqda -10 dB, pauzada -5 dB, oxirida -2 dB
env = np.convolve(np.abs(v[:, 0]), np.ones(2400) / 2400, 'same')
sp = (env > .015).astype(np.float32)
sp = np.convolve(sp, np.ones(int(SR * .3)) / int(SR * .3), 'same')
spf = np.zeros(n, np.float32); spf[:len(sp)] = sp[:n]
db = -10 * np.clip(spf, 0, 1) + -5 * (1 - np.clip(spf, 0, 1))
tt = np.arange(n) / SR
db = np.where(tt > 22.9, np.minimum(-2, db + (tt - 22.9) * 6), db)
g = 10 ** (db / 20) * np.clip(tt / .4, 0, 1) * np.clip((TOTAL - tt) / 1.0, 0, 1)
out[:len(m)] += m * g[:len(m), None]

def sfx(t, name, gain, align='onset'):
    x = load(S + name)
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
    (0.05, Y + 'minimal-pop-click-ui-3-198303.mp3', .10), (0.28, Y + 'minimal-pop-click-ui-3-198303.mp3', .07),
    (0.35, Y + 'Ni Sound - Soft UI - Short Swipe High.wav', .14),
    (0.86, Y + 'Click 01.mp3', .07),
    (2.40, Y + 'Impact_sound_design_hit_chime_resonant_hit_chime_accent_tinkle_fast.mp3', .16, 'peak'),
    (3.02, Y + 'Tactile Click.wav', .22),
    (3.30, Z + 'slide 3.wav', .18),
    (3.55, 'pop.mp3', .10),
    (4.68, Z + 'simple whoosh 1.wav', .16),
    (5.60, Y + 'glass-macos-sound-fx-glass.wav', .10),
    (6.05, Y + 'Impact_sound_design_hit_granular_resonant_hit_granular_accent_thin_faint_crackle.mp3', .14, 'peak'),
    (6.50, Y + 'confirm-tap-394001.mp3', .13),
    (6.72, Z + 'zoom 1.wav', .16),
    (7.36, Y + 'minimal-pop-click-ui-3-198303.mp3', .10), (7.40, Y + 'marker.mp3', .05),
    (8.36, Y + 'minimal-pop-click-ui-3-198303.mp3', .10),
    (9.28, Y + 'minimal-pop-click-ui-3-198303.mp3', .10),
    (10.44, Y + 'jug-pop-1-186886.mp3', .11), (10.51, Y + 'jug-pop-3-186888.mp3', .10), (10.58, Y + 'jug-pop-1-186886.mp3', .10),
    (11.68, Z + 'slide 5.wav', .18),
    (12.24, 'sounds/Impact1.wav', .13),
    (14.30, Y + 'Riser 2.wav', .10, 'end'),
    (13.84, Y + 'DATA 2 (7).wav', .10),
    (15.03, Z + 'simple whoosh 2.wav', .16),
    (15.30, Y + 'ES_Micro, Ticks - Epidemic Sound.mp3', .10),
    (15.92, 'ding.mp3', .17),
    (16.24, Z + 'slide 7.wav', .14),
    (16.40, Y + 'Click 03.mp3', .09),
    (16.98, Z + 'zoom 2.wav', .16),
    (17.90, Y + 'Counter.wav', .09),
    (18.90, Y + 'sample_confirm_success01_kofi_by_miraclei-360153.mp3', .14),
    (18.95, Z + 'slide 9.wav', .16),
    (19.75, 'click-button.mp3', .09),
    (20.24, Y + 'sample_input_typing01_kofi_by_miraclei-363634.mp3', .18),
    (20.62, Y + 'message-envoye-iphone-apple-391098.mp3', .18),
    (21.25, Y + 'Ni Sound - Cute Interface -  Clinking Chimes Notification.wav', .11),
    (22.55, Z + 'long whoosh 1.wav', .15),
]
for it in L: sfx(*it)

pk = np.abs(out).max(); out *= min(1, .97 / pk)
with wave.open(os.path.join(HERE, 'mix1.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok', pk)
