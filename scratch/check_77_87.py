import subprocess, numpy as np
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")

print("Checking Box 77 (حُشِرَتْ)...")
start_sec = 715.0
dur_sec = 20.0
cmd = ['ffmpeg', '-y', '-ss', str(start_sec), '-t', str(dur_sec), '-i', 'assets/audio/qaida/lesson_11.mp3', '-f', 'f32le', '-ac', '1', '-ar', '16000', '-']
p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
audio = np.frombuffer(p.stdout, np.float32)
segs, _ = model.transcribe(audio, language="ar", word_timestamps=True)
for s in segs:
    print(f"[{715000 + s.start*1000:.0f} -> {715000 + s.end*1000:.0f}] {s.text}")
    for w in s.words:
        print(f"   [{715000 + w.start*1000:.0f} -> {715000 + w.end*1000:.0f}] {w.word}")

print("\nChecking Box 87 (يَفْعَلُونَ)...")
start_sec = 822.0
dur_sec = 25.0
cmd = ['ffmpeg', '-y', '-ss', str(start_sec), '-t', str(dur_sec), '-i', 'assets/audio/qaida/lesson_11.mp3', '-f', 'f32le', '-ac', '1', '-ar', '16000', '-']
p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
audio = np.frombuffer(p.stdout, np.float32)
segs, _ = model.transcribe(audio, language="ar", word_timestamps=True)
for s in segs:
    print(f"[{822000 + s.start*1000:.0f} -> {822000 + s.end*1000:.0f}] {s.text}")
    for w in s.words:
        print(f"   [{822000 + w.start*1000:.0f} -> {822000 + w.end*1000:.0f}] {w.word}")

