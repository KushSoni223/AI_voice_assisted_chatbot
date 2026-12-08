import sounddevice as sd
import soundfile as sf
import numpy as np

SAMPLE_RATE = 16000
CHANNELS = 1
DURATION = 5

def record_audio():
    print("recording started...")

    audio_data = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="float32"
    )

    sd.wait()

    print("recording completed...")

    return audio_data

def save_audio(audio_data, file_path):
    sf.write(
        file_path,
        audio_data,
        SAMPLE_RATE
    )

    print(f"Audio saved at: {file_path}")