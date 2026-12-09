import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import TXT, env, segments, align, HERE
out = json.load(open(os.path.join(HERE, 'words.json')))
for k, txt in TXT.items():
    e, dt = env(os.path.join(HERE, f'aud/e{k}.mp3')); segs = segments(e, dt)
    r = align(txt.split(), segs); out['e' + k] = r
    print(k, len(segs), 'segs', [ (round(a,2),round(b,2)) for a,b in segs])
    print('   ', ' | '.join(f"{w}@{a:.2f}" for w, a, b in r))
json.dump(out, open(os.path.join(HERE, 'words.json'), 'w'), ensure_ascii=False)
