import base64
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.api import app


class FakeAgentService:
    def get_response(self, text: str, thread_id: str) -> str:
        return f"**Reply** to {text} in {thread_id}: नमस्ते"


class ApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)
        self.agent_service_patch = patch(
            "app.api.get_agent_service",
            return_value=FakeAgentService(),
        )
        self.agent_service_patch.start()
        self.addCleanup(self.agent_service_patch.stop)

    def test_health_check(self) -> None:
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_chat_streams_audio_and_exposes_response_text(self) -> None:
        async def fake_audio_stream():
            yield {"type": "audio", "data": b"first"}
            yield {"type": "WordBoundary", "data": b"ignored"}
            yield {"type": "audio", "data": b"second"}

        with patch("app.api.edge_tts.Communicate") as communicate:
            communicate.return_value.stream.return_value = fake_audio_stream()

            response = self.client.post(
                "/api/chat/stream",
                json={"text": "hello", "thread_id": "test-thread"},
            )

        expected_text = "**Reply** to hello in test-thread: नमस्ते"
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"firstsecond")
        self.assertEqual(response.headers["content-type"], "audio/mpeg")
        communicate.assert_called_once_with(
            "Reply to hello in test-thread: नमस्ते",
            "en-IN-PrabhatNeural",
        )
        self.assertEqual(
            base64.b64decode(
                response.headers["x-assistant-response"]
            ).decode("utf-8"),
            expected_text,
        )

    def test_chat_rejects_empty_text(self) -> None:
        response = self.client.post(
            "/api/chat/stream",
            json={"text": "", "thread_id": "test-thread"},
        )

        self.assertEqual(response.status_code, 422)


if __name__ == "__main__":
    unittest.main()
