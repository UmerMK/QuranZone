with open('lib/screens/qaida_nooraniyah_screen.dart', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'lessonNumber: 14' in l or 'lesson: 14' in l or 'lessonNumber == 14' in l:
        for j in range(max(0, i-5), min(len(lines), i+15)):
            print(f"{j+1}: {lines[j]}", end="")
        print("="*40)

