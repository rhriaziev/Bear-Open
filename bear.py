import sounddevice as sd
import numpy as np
from scipy.fft import fft
import subprocess

game = r"###" # Путь к игре.
rate = 44100
thereshold = 6.5
launched = False

def get_dominant_frequency(data):
    fft_data = np.abs(fft(data[:, 0]))
    freqs = np.fft.fftfreq(len(fft_data), 1 / rate)
    dominant_freq = abs(freqs[np.argmax(fft_data)])
    return dominant_freq

def callback(indata, frames, time, stat):
    global launched
    volume = np.linalg.norm(indata)
    if volume > thereshold and not launched:
        freq = get_dominant_frequency(indata)
        print(f"Volume: {volume:.1f} | Frequency: {freq:.0f} Hz")
        if 1000 < freq < 4000:
            print("AI AI AI!")
            launched = True
            subprocess.Popen([game])
        elif 200 < freq < 800:
            print("Banochka!")
            launched = True
            subprocess.Popen([game])

with sd.InputStream(callback=callback, samplerate=rate):
    print("Zapis.....................")
    while True:
        sd.sleep(1000)