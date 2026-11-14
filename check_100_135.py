import subprocess
import numpy as np
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")

cmd = [
    'ffmpeg', '-y', '-ss', '100.0', '-to', '135.0',
    '-i', 'assets/audio/qaida/lesson_14.mp3',
    '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'
]
p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
audio = np.frombuffer(p.stdout, np.float32)

segs, _ = model.transcribe(audio, language="ar", word_timestamps=True)
for s in segs:
    print(f"[{100.0+s.start:.2f}s - {100.0+s.end:.2f}s]: {s.text}")
    for w in s.words:
        print(f"  {w.word}: {100.0+w.start:.2f}s - {100.0+w.end:.2f}s")

