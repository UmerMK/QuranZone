with open('lib/screens/qaida_nooraniyah_screen.dart', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'مَرُّوا' in l:
        print(f"Found on line {i+1}")
        for j in range(max(0, i-20), min(len(lines), i+120)):
            print(f"{j+1}: {lines[j]}", end="")
        break
