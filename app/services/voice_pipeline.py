from pathlib import Path

from app.audio.microphone import record_audio, save_audio
from app.audio.speech_to_text import SpeechToText

class VoicePipeline:
    def __init__(self):
        self.speech_to_text = SpeechToText(model_size="base")

        self.audio_path = (
            Path(__file__).resolve().parents[2]
            / "storage"
            / "audio"
            / "latest_recording.wav"
        )

    def listen_and_transcribe(self) -> str:
        print("Listening...")

        audio_data = record_audio()

        self.audio_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        save_audio(audio_data, str(self.audio_path))

        print("Converting speech to text...")

        text = self.speech_to_text.transcribe(
            str(self.audio_path)
        )

        return text