with open('lib/services/qaida_audio_service.dart', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'assets/audio/qaida/lesson_' in l:
        for j in range(max(0, i-10), min(len(lines), i+15)):
            print(f"{j+1}: {lines[j]}", end="")
        print("="*40)
