with open('lib/services/qaida_audio_service.dart', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'mapCell' in l or 'case 20:' in l or 'pageNumber == 20' in l:
        for j in range(max(0, i-5), min(len(lines), i+30)):
            print(f"{j+1}: {lines[j]}", end="")
        print("="*40)

