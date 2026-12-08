
import html
import re

import edge_tts


def clean_text_for_speech(text: str) -> str:
    text = re.sub(r"```[^\n]*\n?(.*?)```", r"\1", text, flags=re.DOTALL)
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"^\s*#{1,6}\s*", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s*>\s?", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s*[-+*]\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s*\d+[.)]\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s*(?:[-*_]\s*){3,}$", "", text, flags=re.MULTILINE)
    text = re.sub(r"(\*\*|__)(.*?)\1", r"\2", text, flags=re.DOTALL)
    text = re.sub(r"~~(.*?)~~", r"\1", text, flags=re.DOTALL)
    text = re.sub(r"(?<!\w)([*_`])([^*_`]+)\1(?!\w)", r"\2", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    return html.unescape(text).strip()


class TextToSpeech:

    def __init__(self, voice="en-IN-PrabhatNeural"):
        self.voice = voice

    async def generate_audio(
        self,
        text: str,
        output_path: str
    ):
        communicate = edge_tts.Communicate(
            clean_text_for_speech(text),
            self.voice
        )

        await communicate.save(output_path)

        print(f"Audio generated: {output_path}")
