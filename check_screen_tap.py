with open('lib/screens/qaida_nooraniyah_screen.dart', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(5280, min(len(lines), 5340)):
    print(f"{i+1}: {lines[i]}", end="")
