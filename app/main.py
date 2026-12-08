
import asyncio

from app.services.voice_assistant import VoiceAssistant


async def main():
    assistant = VoiceAssistant()
    await assistant.run()


if __name__ == "__main__":
    asyncio.run(main())
