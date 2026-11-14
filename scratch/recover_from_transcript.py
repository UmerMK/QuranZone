import json

transcript_path = r'C:\Users\umerm\.gemini\antigravity\brain\9107e239-5ac4-42b0-accd-011a4862eb21\.system_generated\logs\transcript_full.jsonl'

collected_lines = {} # line_number -> line_text

# Steps where read_file output is in content
# In read_file, output starts with line numbers: "1: import ...\n2: ..."
with open(transcript_path, 'r', encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        si = d.get('step_index')
        c = d.get('content', '')
        if 'Showing lines' in c and ('class QaidaAudioService' in c or 'QaidaAudioItem' in c or 'mapCell' in c):
            # Parse lines like "  1: import ..."
            for cl in c.splitlines():
                if ':' in cl:
                    parts = cl.split(':', 1)
                    if parts[0].strip().isdigit():
                        l_num = int(parts[0].strip())
                        l_txt = parts[1]
                        if l_txt.startswith(' '):
                            l_txt = l_txt[1:] # strip single leading space from read_file format
                        collected_lines[l_num] = l_txt

print(f"Total collected lines: {len(collected_lines)}")
if collected_lines:
    max_line = max(collected_lines.keys())
    print(f"Max line number: {max_line}")
    missing = [i for i in range(1, max_line + 1) if i not in collected_lines]
    print(f"Missing lines: {missing}")
    
    with open('scratch/recovered_qaida_audio_service.dart', 'w', encoding='utf-8') as out:
        for i in range(1, max_line + 1):
            out.write(collected_lines.get(i, f"// MISSING LINE {i}") + "\n")
    print("Wrote scratch/recovered_qaida_audio_service.dart")

