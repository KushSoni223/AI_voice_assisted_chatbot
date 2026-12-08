
from app.services.voice_pipeline import VoicePipeline


def main():

    assistant = VoicePipeline()

    recognized_text = assistant.listen_and_transcribe()

    print("\n" + "=" * 40)
    print("VOICE ASSISTANT RECOGNIZED:")
    print("=" * 40)

    print(recognized_text)

    print("=" * 40)


if __name__ == "__main__":
    main()
