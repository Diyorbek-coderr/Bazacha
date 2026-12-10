import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import env, segments, align, HERE
TXT = {
'6': "Ko'pchilik hozir Chat Ji Pi Ti'dan Klod'ga o'tyapti. Lekin o'tganlarning ko'pi uchta muhim sozlamani yoqmaydi. Birinchisi, xotira. Sozlamalarda xotirani yoqing, shunda u oldingi suhbatlaringizni eslab qoladi. Ikkinchisi, shaxsiy ko'rsatma. Profilingizda kimligingizni va qanday javob kerakligini bir marta yozib qo'ying. Uchinchisi, loyihalar. Har bir ish uchun alohida loyiha oching, fayl va ko'rsatmalar bir joyda turadi. To'liq yo'riqnomani olish uchun izohga SOZLAMA deb yozing.",
'7': "Hamma sun'iy intellekt bilan animatsion reels qilyapti, lekin hech kim qanday qilishni ko'rsatmayapti. Men ko'rsataman, oltita qadamda. Birinchi, Klod Kodning kompyuter ilovasini yuklab oling, brauzerda emas. Ikkinchi, kompyuterda bitta papka oching. Uchinchi, yangi chatda Lokalni tanlab, o'sha papkani ulang. To'rtinchi, unga sozlamani tekshir deb yozing, kerakli vositalarni o'zi o'rnatadi. Beshinchi, reels mavzusini yozasiz. Oltinchi, natijaga fikringizni aytasiz, u tuzatadi. Aytgancha, bu videoning o'zi ham shunday qilingan. To'liq yo'riqnoma uchun izohga REELS deb yozing.",
}
out = json.load(open(os.path.join(HERE, 'words.json')))
for k, txt in TXT.items():
    e, dt = env(os.path.join(HERE, f'aud/v{k}.mp3')); segs = segments(e, dt)
    r = align(txt.split(), segs); out[k] = r
    print(k, [(round(a,2),round(b,2)) for a,b in segs])
    print('   ', ' | '.join(f"{w}@{a:.2f}" for w, a, b in r))
json.dump(out, open(os.path.join(HERE, 'words.json'), 'w'), ensure_ascii=False)
