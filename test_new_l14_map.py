proposed_boxes = [
    {"box": 1, "text": "مَرُّوا", "start": 15300, "end": 25500},
    {"box": 2, "text": "رَبِّى", "start": 28500, "end": 38000},
    {"box": 3, "text": "مُدَّتۡ", "start": 39200, "end": 47800},
    {"box": 4, "text": "حُقَّتۡ", "start": 48400, "end": 57000},
    {"box": 5, "text": "خَفَّتۡ", "start": 58200, "end": 68000},
    {"box": 6, "text": "تَبَّتۡ", "start": 68500, "end": 77500},
    {"box": 7, "text": "تَخَلَّتۡ", "start": 78500, "end": 89200},
    {"box": 8, "text": "قُدِّمَتۡ", "start": 89800, "end": 102200},
    {"box": 9, "text": "وَٱلصُّبۡحِ", "start": 102200, "end": 118000},
    {"box": 10, "text": "وَٱلشَّمۡسِ", "start": 120200, "end": 132600},
    {"box": 11, "text": "وَٱلشَّفۡعِ", "start": 136500, "end": 150800}, # Bypasses false start (133.4s - 135.5s)
    {"box": 12, "text": "بِٱلصَّبۡرِ", "start": 151500, "end": 163800},
    {"box": 13, "text": "وَٱلَّيۡلِ", "start": 178700, "end": 192000}, # وَٱلَّيۡلِ alone (وَٱلصَّيۡفِ is 164200-178700)
    {"box": 14, "text": "وَٱلتِّينِ وَٱلزَّيۡتُونِ", "start": 194400, "end": 234800},
    {"box": 15, "text": "سِجِّيلٍ", "start": 235000, "end": 249000},
    {"box": 16, "text": "سِجِّينٌ", "start": 250000, "end": 264500},
    {"box": 17, "text": "مُنفَكِّينَ", "start": 278500, "end": 301000}, # Bypasses stumble (267s - 277s)
    {"box": 18, "text": "فَإِنَّ ٱلۡجَنَّةَ", "start": 325500, "end": 351000}, # Bypasses retakes (301s - 325s)
    {"box": 19, "text": "لِحُبِّ ٱلۡخَيۡرِ", "start": 377000, "end": 396800}, # Bypasses retakes (351s - 376s)
    {"box": 20, "text": "إِذَا ٱلسَّمَآءُ ٱنشَقَّتۡ", "start": 411500, "end": 445500}, # Bypasses retake (400s - 411s)
    {"box": 21, "text": "مَا ٱلطَّارِقُ ٱلنَّجۡمُ", "start": 447000, "end": 483000},
    {"box": 22, "text": "ٱلثَّاقِبُ", "start": 483500, "end": 513500},
    {"box": 23, "text": "مِن شَرِّ ٱلۡوَسۡوَاسِ ٱلۡخَنَّاسِ", "start": 514800, "end": 567500}
]

print(f"Total boxes: {len(proposed_boxes)}")
for i, b in enumerate(proposed_boxes):
    gap = ""
    if i > 0:
        prev_end = proposed_boxes[i-1]["end"]
        diff = b["start"] - prev_end
        gap = f" | gap from prev: {diff}ms"
    dur = b["end"] - b["start"]
    print(f"Box {b['box']:2d}: {b['text']:30s} [{b['start']:6d} - {b['end']:6d} ms | dur: {dur/1000.0:5.2f}s]{gap}")

