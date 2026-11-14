import json

with open('scratch_l14_forensic.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total boxes: {len(data)}\n")
for item in data:
    box = item.get('box')
    text = item.get('text')
    start_ms = item.get('current_start_ms')
    end_ms = item.get('current_end_ms')
    print(f"==================================================")
    print(f"BOX {box}: {text} (Current: {start_ms}ms - {end_ms}ms | {start_ms/1000:.2f}s - {end_ms/1000:.2f}s)")
    segments = item.get('segments', [])
    print(f"Segments ({len(segments)}):")
    for s in segments:
        words = s.get('words', [])
        w_str = " | ".join([f"{w['word']} ({w['start']:.2f}-{w['end']:.2f}s)" for w in words])
        print(f"  [{s['start']:.2f}s -> {s['end']:.2f}s]: {s['text']}")
        print(f"    Words: {w_str}")
    print()
