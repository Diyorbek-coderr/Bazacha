"""Matn + pauzalar -> so'z vaqtlari (DP). python3 align.py"""
import subprocess, re, json, numpy as np, os
HERE = os.path.dirname(os.path.abspath(__file__))
TXT = {
 '3': "Bitta kunda sun'iy intellekt bilan qancha ish qilsa bo'lishini ko'rsataymi? Ertalab bir oylik kontent reja tayyor. Tushgacha o'ttizta post matni. Kunduzi reklama uchun rasmlar. Kechqurun esa ovozi bilan tayyor video. Ilgari bunga butun bir jamoa kerak edi. Hozir bitta odam va to'g'ri vositalar yetadi. Buni qanday qilishni klubda qadam-baqadam ko'rsataman. Izohga KLUB deb yozing.",
 '4': "Oldin bitta videoni montaj qilishga soatlab vaqt ketardi. Kadr tanlash, subtitr, ovozni tozalash, rang... Hozir buning ko'pini sun'iy intellekt bir necha daqiqada qilib beradi. Lekin bitta narsani u hech qachon qila olmaydi. Bu did. Qaysi kadr kuchli, qayeri ortiqcha, buni faqat siz hal qilasiz. Sun'iy intellekt bilan montajni o'rganmoqchi bo'lsangiz, izohga MONTAJ deb yozing.",
 '5': "Bir narsani aytaymi? Bu videoda hech kim ovoz bermagan. Hozir eshitayotganingiz sun'iy intellekt. Men faqat matnni yozdim, qolganini u qildi, o'zbek tilida, tabiiy ohangda. Endi reklama, kurs yoki YouTube uchun studiyaga borish shart emas. Qaysi vosita va qanday sozlamalar bilan qilganimni bilmoqchi bo'lsangiz, izohga OVOZ deb yozing.",
}
def env(path):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'],
                                     capture_output=True).stdout, np.float32)
    n = 160  # 20 ms
    return np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + n] ** 2)) + 1e-7) for i in range(0, len(x) - n, n)]), .02

def segments(e, dt, thr=-40, minpause=.16):
    sp = e > thr; segs = []; i = 0; N = len(sp)
    while i < N:
        if sp[i]:
            j = i
            while j < N and sp[j]: j += 1
            segs.append([i * dt, j * dt]); i = j
        else: i += 1
    out = [segs[0]]
    for s in segs[1:]:
        if s[0] - out[-1][1] < minpause: out[-1][1] = s[1]
        else: out.append(s)
    return [s for s in out if s[1] - s[0] > .06]

def syl(w): return max(1, len(re.findall(r"[aeiouAEIOU]", w))) + .5

def align(words, segs):
    W = [syl(w) for w in words]; S = len(segs); N = len(words)
    rate = sum(b - a for a, b in segs) / sum(W)
    cum = np.concatenate([[0], np.cumsum(W)])
    INF = 1e18; dp = np.full((S + 1, N + 1), INF); bk = np.zeros((S + 1, N + 1), int); dp[0][0] = 0
    for s in range(1, S + 1):
        d = segs[s - 1][1] - segs[s - 1][0]
        for j in range(1, N + 1):
            for i in range(max(0, j - 25), j):
                if dp[s - 1][i] >= INF: continue
                pred = (cum[j] - cum[i]) * rate
                cost = ((pred - d) / max(d, .3)) ** 2
                if s < S and words[j - 1][-1] not in ",.?!:": cost += .6   # pauza punktuatsiyada bo'lsin
                if dp[s - 1][i] + cost < dp[s][j]: dp[s][j] = dp[s - 1][i] + cost; bk[s][j] = i
    # segmentlar so'zsiz qolishi mumkin emas; oxiridan qayt
    res = []; j = N
    for s in range(S, 0, -1):
        i = bk[s][j]; a, b = segs[s - 1]; tot = cum[j] - cum[i]; t = a
        grp = []
        for k in range(i, j):
            d = (b - a) * W[k] / tot; grp.append([words[k], round(t, 3), round(t + d, 3)]); t += d
        res = grp + res; j = i
    return res

if __name__ == '__main__':
    out = json.load(open(os.path.join(HERE, 'words.json')))
    for k, txt in TXT.items():
        e, dt = env(os.path.join(HERE, f'aud/s{k}.mp3')); segs = segments(e, dt)
        words = txt.split(); r = align(words, segs); out[k] = r
        print(k, len(segs), 'segs')
        for w in r: print('  ', w)
    json.dump(out, open(os.path.join(HERE, 'words.json'), 'w'), ensure_ascii=False)
