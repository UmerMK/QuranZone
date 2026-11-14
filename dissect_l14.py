import json
import numpy as np

with open('scratch_l14_forensic.json', 'r', encoding='utf-8') as f:
    boxes = json.load(f)

for b in boxes:
    box_num = b['box']
    text = b['text']
    start_ms = b['current_start_ms']
    end_ms = b['current_end_ms']
    segs = b.get('segments', [])
    
    print(f"==================================================")
    print(f"BOX {box_num}: {text} (Assigned in JSON: {start_ms} - {end_ms} ms)")
    
    # Collect all words across segments
    all_words = []
    for s in segs:
        for w in s.get('words', []):
            all_words.append(w)
            
    print(f"Detected {len(all_words)} words:")
    for w in all_words:
        print(f"  {w['word']}: {w['start']:.2f}s - {w['end']:.2f}s ({int(w['start']*1000)} - {int(w['end']*1000)} ms)")
    print()

