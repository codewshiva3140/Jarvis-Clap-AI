# 👏 Clapvis – Clap-Based AI Agent

A smart AI-powered desktop assistant that listens for a clap 👏 and instantly opens applications or websites — bringing hands-free automation to your system.

---

## 🚀 Features
- 🎤 Real-time clap detection using microphone
- ⚡ Instantly launches apps & websites
- 🧠 Lightweight and fast (Python-based)
- 🔧 Easily customizable targets
- ⏱️ Cooldown system to prevent multiple triggers

---

## 🛠️ Tech Stack
- Python
- PyAudio
- NumPy
- Webbrowser
- Subprocess


## 🔊 Sound Sensitivity Tester (Optional)

Before using the clap detection feature, you can test your microphone sensitivity using this simple script.

This helps you find the right **THRESHOLD** value for your environment.

### 🧪 Test Script

```python
import pyaudio
import numpy as np

CHUNK = 1024
RATE = 44100

p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paInt16,
                channels=1,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK)

print("Make some noise... clap, talk, snap (Ctrl+C to stop)")

try:
    while True:
        data = stream.read(CHUNK, exception_on_overflow=False)
        audio = np.frombuffer(data, dtype=np.int16)
        peak = np.max(np.abs(audio))
        if peak > 500:   # ignore silence
            print(f"Peak: {peak}")

except KeyboardInterrupt:
    print("\nDone.")

finally:
    stream.stop_stream()
    stream.close()
    p.terminate()
