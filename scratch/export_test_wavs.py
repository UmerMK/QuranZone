import subprocess

# Export box 77 and box 87 to wav to inspect
cmd = ['ffmpeg', '-y', '-ss', '719.0', '-t', '10.0', '-i', 'assets/audio/qaida/lesson_11.mp3', 'scratch/box77_hushirat.wav']
subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

cmd = ['ffmpeg', '-y', '-ss', '825.0', '-t', '19.0', '-i', 'assets/audio/qaida/lesson_11.mp3', 'scratch/box87_yaf3aloon.wav']
subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

print("Exported box77 and box87 wavs")

