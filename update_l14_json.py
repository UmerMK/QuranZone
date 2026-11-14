import json

with open('assets/audio/qaida/lesson_14.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

new_bounds = {
    1:  (15300, 25500),
    2:  (28500, 38000),
    3:  (39200, 47800),
    4:  (48400, 57000),
    5:  (58200, 68000),
    6:  (68500, 77500),
    7:  (78500, 89200),
    8:  (89800, 101800),
    9:  (102200, 118000),
    10: (120200, 132600),
    11: (136500, 150800), # False start (133.4s-135.5s) bypassed
    12: (151500, 163800),
    13: (178700, 192000), # وَٱلَّيۡلِ alone (وَٱلصَّيۡفِ is 164.2s-178.7s)
    14: (194400, 234800),
    15: (235000, 249000),
    16: (250000, 264500),
    17: (278500, 301000), # Stumble (267s-277s) bypassed
    18: (325500, 351000), # Retakes (301s-325s) bypassed
    19: (377000, 396800), # Retakes (351s-376s) bypassed
    20: (411500, 445500), # Retakes (400s-411s) bypassed
    21: (447000, 483000),
    22: (483500, 513500),
    23: (514800, 567500)
}

boxes = d.get('grid_boxes', [])
for b in boxes:
    num = b.get('grid_box_number')
    if num in new_bounds:
        s, e = new_bounds[num]
        b['single_tap_start_ms'] = s
        b['single_tap_end_ms'] = e
        print(f"Updated Box {num}: {b.get('direct_text')} -> {s} - {e} ms")

with open('assets/audio/qaida/lesson_14.json', 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print("\nSuccessfully updated assets/audio/qaida/lesson_14.json!")

