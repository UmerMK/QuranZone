import subprocess
import numpy as np
import json
from faster_whisper import WhisperModel

print("Loading Whisper model...")
model = WhisperModel("small", device="cpu", compute_type="int8")

with open('assets/audio/qaida/lesson_14.json', 'r', encoding='utf-8') as f:
    d = json.load(f)
boxes = d['grid_boxes']

# The audio file
audio_path = 'assets/audio/qaida/lesson_14.mp3'

results = []

for b in boxes:
    num = b['grid_box_number']
    text = b['direct_text']
    s_ms = b['single_tap_start_ms']
    e_ms = b['single_tap_end_ms']
    
    # Give a 1s margin before start and 1s margin after end to inspect false starts or cutoffs
    window_s = max(0.0, (s_ms / 1000.0) - 1.0)
    window_e = (e_ms / 1000.0) + 1.5
    
    cmd = [
        'ffmpeg', '-y', '-ss', str(window_s), '-to', str(window_e),
        '-i', audio_path,
        '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    audio = np.frombuffer(p.stdout, np.float32)
    
    segs, _ = model.transcribe(audio, language="ar", word_timestamps=True)
    
    box_info = {
        "box": num,
        "text": text,
        "current_start_ms": s_ms,
        "current_end_ms": e_ms,
        "segments": []
    }
    
    for seg in segs:
        t_start = seg.start + window_s
        t_end = seg.end + window_s
        words = []
        if seg.words:
            for w in seg.words:
                words.append({
                    "word": w.word,
                    "start": round(w.start + window_s, 2),
                    "end": round(w.end + window_s, 2)
                })
        box_info["segments"].append({
            "start": round(t_start, 2),
            "end": round(t_end, 2),
            "text": seg.text.strip(),
            "words": words
        })
    results.append(box_info)

with open('scratch_l14_forensic.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("Forensic analysis completed and saved to scratch_l14_forensic.json!")

