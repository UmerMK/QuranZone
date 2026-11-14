with open('android/app/build.gradle.kts', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'signingConfigs' in l or 'buildTypes' in l:
        for j in range(max(0, i-2), min(len(lines), i+30)):
            print(f"{j+1}: {lines[j]}", end="")
        print("="*40)

