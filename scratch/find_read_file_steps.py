import json

transcript_path = r'C:\Users\umerm\.gemini\antigravity\brain\9107e239-5ac4-42b0-accd-011a4862eb21\.system_generated\logs\transcript_full.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        si = d.get('step_index')
        if si in [220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230]:
            print(f"Step {si}: type={d.get('type')}, source={d.get('source')}, content_len={len(d.get('content',''))}")
            c = d.get('content', '')
            if 'class QaidaAudioService' in c:
                print(f"Found class QaidaAudioService in step {si}!")
                with open(f'scratch/step_{si}_content.txt', 'w', encoding='utf-8') as out:
                    out.write(c)

