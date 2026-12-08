from pathlib import Path

from app.audio.microphone import record_audio, save_audio

def main():
    audio_data = record_audio()

    output_path = Path("storage/audio/test_recording.wav")

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    save_audio(audio_data, str(output_path))

if __name__ == "__main__":
    main()