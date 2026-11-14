import subprocess
import numpy as np
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")

cmd = [
    'ffmpeg', '-y', '-ss', '0.0', '-to', '18.0',
    '-i', 'assets/audio/qaida/lesson_14.mp3',
    '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'
]
p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
audio = np.frombuffer(p.stdout, np.float32)

segs, _ = model.transcribe(audio, language="ar", word_timestamps=True)
for s in segs:
    print(f"[{s.start:.2f}s - {s.end:.2f}s]: {s.text}")
    for w in s.words:
        print(f"  {w.word}: {w.start:.2f}s - {w.end:.2f}s")

