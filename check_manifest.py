with open('android/app/src/main/AndroidManifest.xml', 'r', encoding='utf-8') as f:
    text = f.read()

for line in text.splitlines():
    if 'provider' in line or 'authority' in line:
        print(line)

