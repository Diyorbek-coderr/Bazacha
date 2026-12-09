"""eski (Seed) vaqt <-> yangi (ElevenLabs) vaqt xaritasi. fwd: yangi->eski, inv: eski->yangi"""
import json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OLD_TOTAL = {'3': 30.4, '4': 24.6, '5': 21.0}
def anchors(k):
    d = json.load(open(os.path.join(HERE, 'words.json'))); o, n = d[k], d['e' + k]
    A = [(0.0, 0.0)]
    for i in range(len(o)):
        if i == 0 or o[i - 1][0][-1] in '.?!,' :
            A.append((n[i][1], o[i][1]))
    A.append((n[-1][2], o[-1][2]))
    tail = OLD_TOTAL[k] - o[-1][2]; A.append((n[-1][2] + tail, OLD_TOTAL[k]))
    A = sorted(set(A)); xs = [A[0]]
    for a in A[1:]:
        if a[0] > xs[-1][0] + .05 and a[1] > xs[-1][1] + .05: xs.append(a)
    return np.array([a for a, b in xs]), np.array([b for a, b in xs])
def maps(k):
    N, O = anchors(k)
    return (lambda t: float(np.interp(t, N, O))), (lambda t: float(np.interp(t, O, N))), round(N[-1], 2)
if __name__ == '__main__':
    for k in '345':
        N, O = anchors(k); print(k, 'TOTAL', round(N[-1], 2), [(round(a, 2), round(b, 2)) for a, b in zip(N, O)])
