
import edge_tts


class TextToSpeech:

    def __init__(self, voice="en-IN-PrabhatNeural"):
        self.voice = voice

    async def generate_audio(
        self,
        text: str,
        output_path: str
    ):
        communicate = edge_tts.Communicate(
            text,
            self.voice
        )

        await communicate.save(output_path)

        print(f"Audio generated: {output_path}")
