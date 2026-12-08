import sounddevice as sd
import soundfile as sf

def play_audio(file_path: str):
    audio_data, sample_rate = sf.read(file_path)

    print("playing audio...")

    sd.play(audio_data, sample_rate)

    sd.wait()

    print("playback completed...")