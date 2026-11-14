import json

def run_audit():
    with open('l14_full_transcription.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    with open('assets/audio/qaida/lesson_14.json', 'r', encoding='utf-8') as f:
        l14_data = json.load(f)

    boxes = l14_data.get('grid_boxes', [])
    segments = data.get('segments', [])
    words = data.get('words', [])

    print(f"Total duration: {data['duration']:.2f}s")
    print(f"Total segments: {len(segments)}")
    print(f"Total words: {len(words)}")

    # Print all segments with their timestamp range and text
    print("\n--- ALL TRANSCRIBED SEGMENTS ---")
    for idx, s in enumerate(segments):
        print(f"[{s['start']:6.2f}s - {s['end']:6.2f}s] Seg {idx+1}: {s['text']}")

if __name__ == '__main__':
    run_audit()

