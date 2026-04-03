import pyaudio
import numpy as np
import webbrowser
import subprocess
import time

# --- Settings ---
CHUNK = 1024
RATE = 44100
THRESHOLD = 800        # ← lowered to match your mic
COOLDOWN = 1.5

# --- Add your apps and websites here ---
TARGETS = [
    
    "https://music.youtube.com/",
    "https://claude.ai/new",
    r"C:\Users\shiva\Antigravity\Antigravity.exe"
    # r"C:\Program Files\Spotify\Spotify.exe","
]

# --- Setup Mic ---
p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paInt16,
                channels=1,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK)

print("Listening for claps... (Ctrl+C to stop)")

last_clap_time = 0

try:
    while True:
        data = stream.read(CHUNK, exception_on_overflow=False)
        audio = np.frombuffer(data, dtype=np.int16)
        peak = np.max(np.abs(audio))          # peak instead of mean

        current_time = time.time()

        if peak > THRESHOLD and (current_time - last_clap_time) > COOLDOWN:
            print(f"Clap detected! Opening {len(TARGETS)} target(s)...")
            last_clap_time = current_time

            for target in TARGETS:
                if target.startswith("http"):
                    webbrowser.open(target)
                else:
                    subprocess.Popen(target, shell=True)
                time.sleep(0.3)

except KeyboardInterrupt:
    print("\nStopped.")
finally:
    stream.stop_stream()
    stream.close()
    p.terminate()