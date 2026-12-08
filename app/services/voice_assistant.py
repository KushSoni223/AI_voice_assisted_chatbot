
from pathlib import Path

from app.services.voice_pipeline import VoicePipeline
from app.services.agent_service import AgentService

from app.audio.text_to_speech import TextToSpeech
from app.audio.audio_player import play_audio


class VoiceAssistant:
    def __init__(self):
        print("Initializing Voice Assistant...")

        self.voice_pipeline = VoicePipeline()
        self.agent_service = AgentService()
        self.text_to_speech = TextToSpeech()

        self.audio_output_path = (
            Path(__file__).resolve().parents[2]
            / "storage"
            / "audio"
            / "assistant_response.mp3"
        )

        print("Voice Assistant is ready!")

    async def speak(self, text: str):
        self.audio_output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        await self.text_to_speech.generate_audio(
            text,
            str(self.audio_output_path)
        )

        play_audio(str(self.audio_output_path))

    
    async def run(self):

        print("\nVoice Assistant started!")
        print("Say 'exit', 'quit', or 'stop assistant' to stop.\n")

        while True:

            try:
                user_input = self.voice_pipeline.listen_and_transcribe()

                if not user_input:
                    print("\nI couldn't understand you. Please try again.")
                    continue

                print(f"\nYou said: {user_input}")

                # Check whether the user wants to exit
                exit_commands = [
                    "exit",
                    "quit",
                    "stop assistant",
                    "goodbye"
                ]

                if user_input.lower().strip().rstrip(".!?") in exit_commands:
                    print("\nGoodbye! Shutting down the assistant.")
                    break

                print("\nThinking...")

                response = self.agent_service.get_response(user_input)

                print(f"\nAssistant: {response}")

                await self.speak(response)

            except KeyboardInterrupt:
                print("\nAssistant stopped by user.")
                break

            except Exception as error:
                print(f"\nAn error occurred: {error}")
                print("Let's try again.")
