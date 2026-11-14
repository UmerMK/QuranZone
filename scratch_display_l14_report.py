import json

with open('scratch_l14_forensic.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=" * 80)
print("FORENSIC AUDIT REPORT: LESSON 14 (تَدْرِيبَاتٌ عَلَى الشَّدَّةِ)")
print("=" * 80)

for b in data:
    num = b['box']
    text = b['text']
    curr_s = b['current_start_ms'] / 1000.0
    curr_e = b['current_end_ms'] / 1000.0
    
    full_text_parts = []
    for s in b['segments']:
        full_text_parts.append(f"[{s['start']:.2f} - {s['end']:.2f}] {s['text']}")
    
    print(f"\n▶ BOX {num:2d}: {text} (Current Window: {curr_s:.2f}s - {curr_e:.2f}s)")
    for p in full_text_parts:
        print(f"   {p}")

