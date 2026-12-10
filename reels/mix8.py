import subprocess, numpy as np, wave, os
from scipy.ndimage import uniform_filter1d
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__))
S = '/tmp/claude-0/s/252544754133/scratchpad/sfx_dl/sfx/'
UP = '/root/.claude/uploads/ae437e73-19a8-5c80-b650-70ffc7a8b845/'
TOTAL = 41.5; n = int(TOTAL * SR)
SHIFT = [(10.2, .5), (16.8, .3), (22.8, .9), (26.8, .7), (34.0, .6)]
def F(t): return t + sum(d for a, d in SHIFT if t >= a)
def load(p, af=None, ss=0, t=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss: cmd += ['-ss', str(ss)]
    cmd += ['-i', p]
    if t: cmd += ['-t', str(t)]
    if af: cmd += ['-af', af]
    cmd += ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
out = np.zeros((n, 2), np.float32)
v = load(os.path.join(HERE, 'aud/v8.mp3'))
v *= 10 ** (-17 / 20) / rms(v[np.abs(v).mean(1) > .01])
cuts = [0] + [a for a, d in SHIFT] + [36.0]
vv = np.zeros((n, 2), np.float32)
for a, b in zip(cuts, cuts[1:]):
    seg = v[int(a * SR):int(b * SR)].copy(); L = len(seg); fd = int(.02 * SR)
    seg[:fd] *= np.linspace(0, 1, fd)[:, None]; seg[-fd:] *= np.linspace(1, 0, fd)[:, None]
    s = int(F(a) * SR); vv[s:s + L] += seg[:n - s]
out += vv
m = load(UP + 'c43d02f8-Gibran_Alcocer_Idea_25_Piano_Version.m4a', af='equalizer=f=1800:t=q:w=1.2:g=-4', ss=0, t=TOTAL)[:n]
m *= 10 ** (-17 / 20) / rms(m)
env = uniform_filter1d(np.abs(vv[:, 0]), 2400)
sp = uniform_filter1d((env > .015).astype(np.float32), int(SR * .35))
db = -9 * np.clip(sp, 0, 1) - 3.5 * (1 - np.clip(sp, 0, 1))
tt = np.arange(n) / SR
db = np.where(tt > 38.9, np.minimum(-1, db + (tt - 38.9) * 5), db)
g = 10 ** (db / 20) * np.clip(tt / 1.2, 0, 1) * np.clip((TOTAL - tt) / 2.2, 0, 1)
out[:len(m)] += m * g[:len(m), None]
def add(t, x, gain):
    x = x / (np.abs(x).max() + 1e-9) * gain; s = int(t * SR)
    if s < 0: x = x[-s:]; s = 0
    e = min(n, s + len(x)); out[s:e] += x[:e - s]
t_ = np.arange(int(SR * .05)) / SR
tick = np.sin(2 * np.pi * 2400 * t_) * np.exp(-t_ * 140) + np.sin(2 * np.pi * 900 * t_) * np.exp(-t_ * 80) * .5
tick = np.stack([tick, tick], 1)
for k in range(12): add(.6 + k * .5, tick, .05 * (1 - k / 14))      # soat tiqillashi
def thud(f0=44, d=1.6):
    t = np.arange(int(SR * d)) / SR; x = np.sin(2 * np.pi * (f0 * t + 18 * (1 - np.exp(-t * 10)) / 10)) * np.exp(-t * 2.6)
    return np.stack([x, x], 1)
add(F(7.9) - 0.05 + 0, thud(), .22) if False else add(7.85, thud(), .22)
add(22.45, thud(40, 2.0), .25)
hb = load(S + 'Yurak urushi.mp3', af='lowpass=f=300')
add(25.9, hb, .16)
wh = load(S + 'Whoosh-Sound-Effect-HD-No-Copyright.m4a', af='lowpass=f=3000')
for tt_ in [12.1, 17.8, 20.9, 29.2, 36.85]: add(tt_ - .2, wh, .035)
r = np.random.default_rng(2).standard_normal(int(SR * 1.6)); env_r = (np.arange(len(r)) / len(r)) ** 3
from scipy.signal import butter, sosfilt
r = sosfilt(butter(2, 3000, 'high', fs=SR, output='sos'), r) * env_r; add(29.3, np.stack([r, r], 1), .05)
pk = np.abs(out).max(); out *= min(1, .97 / pk)
with wave.open(os.path.join(HERE, 'mix8.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok', pk)
