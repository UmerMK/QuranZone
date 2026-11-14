import json

transcript_path = r'C:\Users\umerm\.gemini\antigravity\brain\9107e239-5ac4-42b0-accd-011a4862eb21\.system_generated\logs\transcript_full.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        si = d.get('step_index')
        if si <= 35:
            content = d.get('content', '')
            calls = d.get('tool_calls', [])
            if any('qaida_audio_service' in str(c) for c in calls) or 'qaida_audio_service' in content:
                print(f"Step {si}: type={d.get('type')}, calls={calls}")
                if calls:
                    for c in calls:
                        print("  Call:", c.get('name'), c.get('args', {}).get('CommandLine', '') or c.get('args', {}).get('Path', ''))

