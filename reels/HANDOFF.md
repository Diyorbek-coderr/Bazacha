# Reels pipeline — handoff

Instagram motion reels for @oripov_diyorbek. Uzbek, viewer addressed as "siz", no full stop at the end of on-screen headlines, blue accent, the AI tool is never named.

## Status

| # | Keyword | Status |
|---|---|---|
| 1 | KLUB | Done: `out/KLUB_v1.mp4`. User: "uuu yoqdi 🔥" |
| 2 | PROMPT | Done: `out/PROMPT_v1.mp4`. User: "chotki" |
| 3 | KLUB | Voice still needed |
| 4 | MONTAJ | Voice still needed |
| 5 | OVOZ | Voice still needed |

## Voice

- ElevenLabs, voice Adizzbek `v4cqTf6wc2CXwA2tR7TF`, model `eleven_v4`, one take each (`generations_count` 1).
- The Higgsfield clone was rejected: it mispronounces words.
- After generating, save the word timings into `words.json` under the keys "3", "4", "5" as `[text, start, end]`.

## Approved scripts

3. Bitta kunda sun'iy intellekt bilan qancha ish qilsa bo'lishini ko'rsataymi? Ertalab bir oylik kontent reja tayyor. Tushgacha o'ttizta post matni. Kunduzi reklama uchun rasmlar. Kechqurun esa ovozi bilan tayyor video. Ilgari bunga butun bir jamoa kerak edi. Hozir bitta odam va to'g'ri vositalar yetadi. Buni qanday qilishni klubda qadam-baqadam ko'rsataman. Izohga KLUB deb yozing.
4. Oldin bitta videoni montaj qilishga soatlab vaqt ketardi. Kadr tanlash, subtitr, ovozni tozalash, rang... Hozir buning ko'pini sun'iy intellekt bir necha daqiqada qilib beradi. Lekin bitta narsani u hech qachon qila olmaydi. Bu did. Qaysi kadr kuchli, qayeri ortiqcha, buni faqat siz hal qilasiz. Sun'iy intellekt bilan montajni o'rganmoqchi bo'lsangiz, izohga MONTAJ deb yozing.
5. Bir narsani aytaymi? Bu videoda hech kim ovoz bermagan. Hozir eshitayotganingiz sun'iy intellekt. Men faqat matnni yozdim, qolganini u qildi, o'zbek tilida, tabiiy ohangda. Endi reklama, kurs yoki YouTube uchun studiyaga borish shart emas. Qaysi vosita va qanday sozlamalar bilan qilganimni bilmoqchi bo'lsangiz, izohga OVOZ deb yozing.

## Style

The look follows the "refined.motion" references.

- **Look:** a dashboard of thick white and dark rounded widgets with an extruded edge and soft shadow, on a light grey radial background.
- **Camera:** moves continuously through a world canvas, diving into each widget on cue. Fast moves get motion blur. It ends by zooming out to an overview.
- **Animation:** kinetic mixed typography (Light words next to Black italic words), spring pop-ins.
- **Instagram safe zone:** keep content out of the top 250 px, bottom 420 px and right 140 px. The screen centre maps to (505, 880).
- **Ending:** each video ends with a comment-input widget typing the keyword, then a send button.

Build each new video as `v3r.py` etc., copying the structure of `v2r.py`: `WG` layout, `CAM` keys, one content function per widget. Give each video a new layout so they don't look the same.

## Audio

`mix1.py` and `mix2.py` hold the mix:

- voice normalised to about -17 dB RMS;
- music: the user's Interstellar cover, EQ dip at 1.8 kHz, ducked to -10 dB under speech and -5 dB in pauses;
- real SFX from the user's library, gain 0.07–0.2;
- final pass: loudnorm -14 LUFS.

Source files:

- The SFX library is a zip on Google Drive: https://drive.google.com/file/d/1PHyqsOZOvr17DeRKn7Yx2VrNKZ0enM7V/view. Extract it with Python `zipfile` and decode names cp437 → utf-8. `_sfx_catalog.json` lists the files.
- The music is the user's upload, `Interstellar_theme_tiktok_version_cover_by_dorian_marko.m4a`. Ask for it again if the upload folder is empty.

## Render

- `python3 v2r.py prev 0.5,2.0,... prev.jpg` gives a preview sheet.
- `python3 v2r.py part A B` renders frames A to B. Run 4 parts in the background, then concat them with the mix: ffmpeg crf 21, maxrate 6M. Keep the output under 20 MB.
- The scripts import `engine.py` from `/tmp/.../scratchpad/work`. Fix the `sys.path` line to `reels/engine`.

## Publishing (not done yet)

- ChatPlace/Virale, botId `91cf7212-58e1-4891-bb94-066858addb6b`.
- Upload each video with Higgsfield `media_upload` and `media_confirm`; the returned cloudfront URL is the videoUrl.
- 5 posts a day, 10 minutes apart: 4 with `trialMode` auto and 1 regular.
- Set `publishType=reel`, `isAiGenerated=true`, and a unique `idempotencyKey` for each post.
