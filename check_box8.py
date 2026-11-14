import subprocess
import numpy as np
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")

cmd = [
    'ffmpeg', '-y', '-ss', '88.0', '-to', '104.0',
    '-i', 'assets/audio/qaida/lesson_14.mp3',
    '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'
]
p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
audio = np.frombuffer(p.stdout, np.float32)

segs, _ = model.transcribe(audio, language="ar", word_timestamps=True, initial_prompt="قاف ضمة دال شدة قُدْ دال كَسْرَة دِ قُدِّ مِيمْ فَتْحَة تَاءْ سُكُونْ مَتْ قُدِّمَتْ")
for s in segs:
    print(f"[{88.0+s.start:.2f}s - {88.0+s.end:.2f}s]: {s.text}")
    for w in s.words:
        print(f"  {w.word}: {88.0+w.start:.2f}s - {88.0+w.end:.2f}s")

