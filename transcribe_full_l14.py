import subprocess
import numpy as np
import json
from faster_whisper import WhisperModel
import time

print("Loading Whisper model...")
model = WhisperModel("small", device="cpu", compute_type="int8")

audio_path = 'assets/audio/qaida/lesson_14.mp3'

print("Extracting full audio...")
cmd = [
    'ffmpeg', '-y', '-i', audio_path,
    '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'
]
p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
audio = np.frombuffer(p.stdout, np.float32)
duration = len(audio) / 16000.0
print(f"Total audio duration: {duration:.2f}s ({duration/60.0:.2f} min)")

print("Transcribing full audio with word timestamps...")
t0 = time.time()
segments, info = model.transcribe(
    audio,
    language="ar",
    word_timestamps=True,
    initial_prompt="الدرس الرابع عشر تدريبات على الشدة والسكون مَرُّوا رَبِّي مُدَّتْ حُقَّتْ خَفَّتْ تَبَّتْ تَخَلَّتْ قُدِّمَتْ وَالصُّبْحِ وَالشَّمْسِ وَالشَّفْعِ بِالصَّبْرِ وَاللَّيْلِ وَالتِّينِ وَالزَّيْتُونِ سِجِّيلٍ سِجِّينٍ مُنْفَكِّينَ فَإِنَّ الْجَنَّةَ لِحُبِّ الْخَيْرِ إِذَا السَّمَاءُ انْشَقَّتْ مَا الطَّارِقُ النَّجْمُ الثَّاقِبُ مِنْ شَرِّ الْوَسْوَاسِ الْخَنَّاسِ"
)

all_segments = []
all_words = []

for s in segments:
    words_list = []
    if s.words:
        for w in s.words:
            words_list.append({
                "word": w.word,
                "start": round(w.start, 2),
                "end": round(w.end, 2),
                "probability": round(w.probability, 2)
            })
            all_words.append({
                "word": w.word,
                "start": round(w.start, 2),
                "end": round(w.end, 2)
            })
    all_segments.append({
        "start": round(s.start, 2),
        "end": round(s.end, 2),
        "text": s.text,
        "words": words_list
    })

t1 = time.time()
print(f"Transcription finished in {t1-t0:.2f}s. Total segments: {len(all_segments)}, total words: {len(all_words)}")

with open('l14_full_transcription.json', 'w', encoding='utf-8') as f:
    json.dump({
        "duration": duration,
        "segments": all_segments,
        "words": all_words
    }, f, ensure_ascii=False, indent=2)

print("Saved to l14_full_transcription.json successfully!")

