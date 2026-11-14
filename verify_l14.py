import json

with open('assets/audio/qaida/lesson_14.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

boxes = d.get('grid_boxes', [])
print(f"Total boxes in lesson_14.json: {len(boxes)}")
for b in boxes:
    num = b.get('grid_box_number')
    text = b.get('direct_text')
    s = b.get('single_tap_start_ms')
    e = b.get('single_tap_end_ms')
    print(f"Box {num}: {text} ({s} - {e} ms | {s/1000.0:.2f}s - {e/1000.0:.2f}s, dur: {(e-s)/1000.0:.2f}s)")
