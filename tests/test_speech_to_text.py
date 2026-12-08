
from app.audio.speech_to_text import SpeechToText


def main():

    speech_to_text = SpeechToText(model_size="base")

    result = speech_to_text.transcribe(
        "storage/audio/test_recording.wav"
    )

    print("\nRecognized Text:")
    print(result)


if __name__ == "__main__":
    main()
