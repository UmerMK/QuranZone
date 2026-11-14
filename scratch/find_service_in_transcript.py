import json

transcript_path = r'C:\Users\umerm\.gemini\antigravity\brain\9107e239-5ac4-42b0-accd-011a4862eb21\.system_generated\logs\transcript_full.jsonl'

service_parts = []
with open(transcript_path, 'r', encoding='utf-8') as f:
    for line in f:
        if 'qaida_audio_service.dart' in line:
            d = json.loads(line)
            si = d.get('step_index')
            content = d.get('content', '')
            calls = d.get('tool_calls', [])
            for c in calls:
                if c.get('name') == 'write_file' and 'qaida_audio_service.dart' in c.get('args', {}).get('Path', ''):
                    print(f"Found write_file in step {si}")
                    with open('scratch/qaida_audio_service.dart', 'w', encoding='utf-8') as out_f:
                        out_f.write(c['args']['Content'])
                    print("Wrote scratch/qaida_audio_service.dart from write_file args!")
            if 'Showing lines' in content and ('class QaidaAudioService' in content or 'QaidaAudioItem' in content):
                print(f"Found read_file output in step {si}, len={len(content)}")
                service_parts.append((si, content))

print("Done searching.")

