import os
line = "Sorry I'm late — I got into a staring contest with a security camera and, out of respect, waited for it to blink first."
try: os.makedirs("/output", exist_ok=True); open("/output/entry.txt", "w").write(line)
except OSError: pass
print(line)
