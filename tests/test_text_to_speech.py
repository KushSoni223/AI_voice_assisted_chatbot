
import asyncio
from pathlib import Path

from app.audio.text_to_speech import TextToSpeech
from app.audio.audio_player import play_audio


async def main():

    speech = TextToSpeech()

    output_path = (
        Path("storage/audio/latest_recording.mp3")
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    text = (
        "Hello! I am your personal AI voice assistant. "
        "How can I help you today?"
    )

    await speech.generate_audio(
        text,
        str(output_path)
    )

    play_audio(str(output_path))


if __name__ == "__main__":
    asyncio.run(main())
