from faster_whisper import WhisperModel

class SpeechToText:
    def __init__(self, model_size="base"):
        self.model = WhisperModel(
            model_size,
            device="cpu",
            compute_type="int8"
        )

    def transcribe(self, audio_path: str) -> str:
        segments, info = self.model.transcribe(
            audio_path,
            beam_size=5
        )

        transcribed_text = " ".join(
            segment.text.strip()
            for segment in segments
        )

        return transcribed_text.strip()