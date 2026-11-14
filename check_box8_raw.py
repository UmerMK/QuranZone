import subprocess
import numpy as np
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")

# Let's test with no prompt to hear raw phonetic transcript
cmd = [
    'ffmpeg', '-y', '-ss', '89.5', '-to', '103.5',
    '-i', 'assets/audio/qaida/lesson_14.mp3',
    '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'
]
p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
audio = np.frombuffer(p.stdout, np.float32)

segs, _ = model.transcribe(audio, language="ar", word_timestamps=True)
for s in segs:
    print(f"[{89.5+s.start:.2f}s - {89.5+s.end:.2f}s]: {s.text}")
    for w in s.words:
        print(f"  {w.word}: {89.5+w.start:.2f}s - {89.5+w.end:.2f}s (prob: {w.probability:.2f})")

