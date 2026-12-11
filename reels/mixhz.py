"""Hisobz reel mix: ovoz + musiqa (~12 dB past) + yumshoq SFX -> outhz/mix.wav"""
import os, json, subprocess, wave
import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, sosfilt
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__))
S = '/tmp/claude-0/s/252544754133/scratchpad/sfx_dl/sfx/'
UP = '/root/.claude/uploads/ae437e73-19a8-5c80-b650-70ffc7a8b845/'
cue = json.loads(subprocess.run(['python3', os.path.join(HERE, 'hisobz.py'), 'cues'], capture_output=True, text=True).stdout)
TOTAL = cue['total']; n = int(TOTAL * SR)
def load(p, af=None, ss=0, t=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss)] if ss else []) + ['-i', p] + (['-t', str(t)] if t else []) + (['-af', af] if af else [])
    return np.frombuffer(subprocess.run(cmd + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
out = np.zeros((n, 2), np.float32)
v = load(os.path.join(HERE, 'aud_hisobz', 'voice.mp3'), af='highpass=f=70')
v *= 10 ** (-17 / 20) / rms(v[np.abs(v).mean(1) > .01])
s0 = int(cue['lead'] * SR); L = min(len(v), n - s0); vv = np.zeros((n, 2), np.float32); vv[s0:s0 + L] = v[:L]; out += vv
m = load(UP + '3ce299cb-Interstellar_theme_tiktok_version_cover_by_dorian_marko.m4a', af='equalizer=f=1800:t=q:w=1.2:g=-4,highpass=f=60', t=TOTAL + 1)[:n]
m *= 10 ** (-17 / 20) / rms(m)
env = uniform_filter1d(np.abs(vv[:, 0]), 2400); sp = uniform_filter1d((env > .012).astype(np.float32), int(SR * .4))
db = -12 * np.clip(sp, 0, 1) - 7 * (1 - np.clip(sp, 0, 1)); tt = np.arange(len(m)) / SR
g = 10 ** (db[:len(m)] / 20) * np.clip(tt / .4, 0, 1) * np.clip((TOTAL - tt) / 1.3, 0, 1)
out[:len(m)] += m * g[:, None]
rng = np.random.default_rng(5)
def fire(d=2.5):
    k = int(d * SR); x = sosfilt(butter(2, [300, 3000], 'band', fs=SR, output='sos'), rng.standard_normal(k)) * .3
    cr = np.zeros(k); idx = rng.integers(0, k - 400, 90)
    for i in idx: cr[i:i + 300] += rng.standard_normal(300) * np.exp(-np.arange(300) / 40)
    y = (x + cr) * np.minimum(1, np.arange(k) / (SR * .6)) * np.minimum(1, (k - np.arange(k)) / (SR * .8))
    return np.stack([y, y * .9], 1)
SX = {'whoosh': load(S + 'Whoosh-Sound-Effect-HD-No-Copyright.m4a', af='lowpass=f=2600,afade=t=out:st=0.5:d=0.4', t=.9),
      'tick': load(S + 'Yangi/Click 01.mp3', af='lowpass=f=3500', t=.2),
      'click': load(S + 'Yangi/Click 01.mp3', af='lowpass=f=5000', t=.3),
      'pop': load(S + 'pop.mp3', af='lowpass=f=4000', t=.4),
      'boom': load(S + 'Бас завершение.mp3', af='lowpass=f=900', t=2.5),
      'bell': load(S + 'Колокольчик.mp3', af='lowpass=f=6000', t=1.5),
      'cash': load(S + 'Yangi/Cash Register 3.wav', t=1.5),
      'send': load(S + 'swish.mp3', af='lowpass=f=5000', t=.6), 'fire': fire()}
for t_, k, gain in cue['ev']:
    x = SX[k]
    if len(x) == 0: print('empty', k); continue
    x = x / (np.abs(x).max() + 1e-9) * gain; s = int(t_ * SR); e = min(n, s + len(x))
    if e > s: out[s:e] += x[:e - s]
pk = np.abs(out).max(); out *= min(1, .97 / pk)
os.makedirs(os.path.join(HERE, 'outhz'), exist_ok=True)
with wave.open(os.path.join(HERE, 'outhz', 'mix.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok', round(TOTAL, 2), round(float(pk), 3))
