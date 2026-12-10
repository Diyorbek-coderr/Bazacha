"""11-dekabr editorial reels: ovoz (pauzalar bilan) + musiqa + past SFX.  python3 mix11.py <key>"""
import sys, os, json, subprocess, wave
import numpy as np
from scipy.ndimage import uniform_filter1d
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__))
S = '/tmp/claude-0/s/252544754133/scratchpad/sfx_dl/sfx/'
UP = '/root/.claude/uploads/ae437e73-19a8-5c80-b650-70ffc7a8b845/'
KEY = sys.argv[1]
MUS = {'besh': ('a1c5ff12-Gibran_Alcocer_Idea_2_Official_Visualizer.m4a', 0),
       'prompt': ('3ce299cb-Interstellar_theme_tiktok_version_cover_by_dorian_marko.m4a', 0),
       'montaj': ('c43d02f8-Gibran_Alcocer_Idea_25_Piano_Version.m4a', 8),
       'ovoz': ('a1c5ff12-Gibran_Alcocer_Idea_2_Official_Visualizer.m4a', 40),
       'oyda': ('3ce299cb-Interstellar_theme_tiktok_version_cover_by_dorian_marko.m4a', 25)}
cue = json.loads(subprocess.run(['python3', os.path.join(HERE, 'ed.py'), KEY, 'cues'], capture_output=True, text=True).stdout)
TOTAL = cue['total']; n = int(TOTAL * SR); LEAD, GAP, ENDS = cue['lead'], cue['gap'], cue['ends']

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
v = load(os.path.join(HERE, 'aud11', KEY + '.mp3'))
v *= 10 ** (-17 / 20) / rms(v[np.abs(v).mean(1) > .01])
# gap'larni jumla oxiri bilan keyingi so'z orasidagi sukutga qo'yamiz
cuts = [0] + [e + .04 for e in ENDS[:-1]] + [len(v) / SR]
vv = np.zeros((n, 2), np.float32)
for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
    seg = v[int(a * SR):int(b * SR)].copy(); L = len(seg); fd = int(.015 * SR)
    if L < 2 * fd: continue
    seg[:fd] *= np.linspace(0, 1, fd)[:, None]; seg[-fd:] *= np.linspace(1, 0, fd)[:, None]
    s = int((LEAD + a + GAP * k) * SR); e = min(n, s + L); vv[s:e] += seg[:e - s]
out += vv

mf, off = MUS[KEY]
m = load(UP + mf, af='equalizer=f=1800:t=q:w=1.2:g=-4,highpass=f=60', ss=off, t=TOTAL + 1)[:n]
m *= 10 ** (-17 / 20) / rms(m)
env = uniform_filter1d(np.abs(vv[:, 0]), 2400)
sp = uniform_filter1d((env > .012).astype(np.float32), int(SR * .4))
db = -12 * np.clip(sp, 0, 1) - 7 * (1 - np.clip(sp, 0, 1))
tt = np.arange(len(m)) / SR
g = 10 ** (db[:len(m)] / 20) * np.clip(tt / .8, 0, 1) * np.clip((TOTAL - tt) / 1.6, 0, 1)
out[:len(m)] += m * g[:, None]

def add(t, x, gain, pan=0):
    if len(x) == 0: return
    x = x / (np.abs(x).max() + 1e-9) * gain; s = int(t * SR)
    if s < 0: x = x[-s:]; s = 0
    e = min(n, s + len(x))
    if e > s: out[s:e] += x[:e - s]
wh = load(S + 'Whoosh-Sound-Effect-HD-No-Copyright.m4a', af='lowpass=f=2600,afade=t=out:st=0.5:d=0.4', t=.9)
clk = load(S + 'Yangi/Click 01.mp3', af='lowpass=f=5000', t=.3)
pop = load(S + 'pop.mp3', af='lowpass=f=4000', t=.4)
for t_ in cue['ev']['scene']: add(t_ - .25, wh, .05)
for t_ in cue['ev']['check']: add(t_ - .02, clk, .07)
for t_ in cue['ev']['num']: add(t_ + .05, pop, .06)

pk = np.abs(out).max(); out *= min(1, .97 / pk)
os.makedirs(os.path.join(HERE, 'out11'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out11', f'mix_{KEY}.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok', KEY, round(TOTAL, 2), round(float(pk), 3))
