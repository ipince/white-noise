#!/usr/bin/env python3
"""White noise generator for baby sleep. Runs locally, no internet needed."""

import signal
import sys
import numpy as np
import sounddevice as sd

SAMPLE_RATE = 44100
VOLUME = 0.3  # 0.0 to 1.0

def main():
    print("Baby White Noise Generator")
    print(f"Volume: {int(VOLUME * 100)}%")
    print("Press Ctrl+C to stop\n")
    print("Playing white noise...")

    signal.signal(signal.SIGINT, lambda *_: (print("\nStopping. Goodnight!"), sys.exit(0)))

    def callback(outdata, frames, time_info, status):
        outdata[:] = np.random.randn(frames, 1).astype(np.float32) * VOLUME

    with sd.OutputStream(samplerate=SAMPLE_RATE, channels=1, dtype='float32',
                         callback=callback, blocksize=2048):
        while True:
            sd.sleep(1000)

if __name__ == "__main__":
    main()
