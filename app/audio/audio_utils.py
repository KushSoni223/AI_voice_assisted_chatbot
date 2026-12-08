import soundfile as sf

import numpy as np

def analyze_audio(file_path: str):
    audio_data, sample_rate = sf.read(file_path)

    duration = len(audio_data) / sample_rate

    max_volume = np.max(np.abs(audio_data))

    average_volume = np.mean(np.abs(audio_data))

    return {
        "sample_rate": sample_rate,
        "duration": duration,
        "max_volume": max_volume,
        "average_volume": average_volume
    }
