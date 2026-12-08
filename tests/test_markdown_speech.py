import unittest

from app.audio.text_to_speech import clean_text_for_speech


class CleanTextForSpeechTests(unittest.TestCase):
    def test_removes_common_markdown_syntax_but_keeps_readable_text(self) -> None:
        markdown = (
            "# **Hello**\n"
            "- This is *important*.\n"
            "1. See [the guide](https://example.com).\n"
            "> `Use this`."
        )

        self.assertEqual(
            clean_text_for_speech(markdown),
            "Hello\nThis is important.\nSee the guide.\nUse this.",
        )


if __name__ == "__main__":
    unittest.main()
