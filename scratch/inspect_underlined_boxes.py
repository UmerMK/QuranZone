import json

with open('assets/audio/qaida/lesson_11.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

boxes = d['grid_boxes']

target_words = [
    'حُشِرَتۡ', 'يَفۡعَلُونَ', 'تَقۡوِيمٍ', 'تَسۡنِيمٍ', 'مِنَ ٱلۡمُعۡصِرَاتِ',
    'مَا ٱلۡقَارِعَةُ', 'يَنۡظُرُ ٱلۡمَرۡءُ', 'كَٱلۡفَرَاشِ ٱلۡمَبۡثُوثِ',
    'كَٱلۡعِهۡنِ ٱلۡمَنۡفُوشِ', 'لَيۡلَةُ ٱلۡقَدۡرِ', 'أَخۡرَجَتِ ٱلۡأَرۡضُ',
    'مِنۡ أَهۡلِ ٱلۡكِتَٰبِ', 'عِنۡدَ ذِى ٱلۡعَرۡشِ', 'يَمۡنَعُونَ ٱلۡمَاعُونَ',
    'وَهُوَ ٱلۡغَفُورُ ٱلۡوَدُودُ ذُو ٱلۡعَرۡشِ ٱلۡمَجِيدُ',
    'لَقَدۡ خَلَقۡنَا ٱلۡإِنۡسَٰنَ فِىٓ أَحۡسَنِ تَقۡوِيمٍ',
    'أَعۡطَيۡنَٰكَ ٱلۡكَوْثَرَ', 'ءَآلۡـَٰٔنَ'
]

for b in boxes:
    txt = b.get('direct_text', '')
    num = b.get('grid_box_number')
    for tw in target_words:
        if tw in txt or txt in tw:
            s = b.get('single_tap_start_ms')
            e = b.get('single_tap_end_ms')
            dur = (e - s) / 1000.0 if s and e else 0
            note = b.get('ai_note', '')
            print(f"Box #{num:3d}: {txt:<25} [{s} -> {e}] ({dur:.2f}s) Note: {note}")

