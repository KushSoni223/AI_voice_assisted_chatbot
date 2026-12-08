from app.llm.model import get_llm
from app.llm.prompts import get_assistant_prompt

class AssistantService:
    def __init__(self):
        self.model = get_llm()

        self.prompt = get_assistant_prompt()

        self.chain = self.prompt | self.model

    def get_response(self, user_input: str) -> str:
        response = self.chain.invoke({"user_input": user_input})

        if isinstance(response.content, str):
            return response.content

        return "".join(
            block.get("text", "")
            for block in response.content
            if isinstance(block, dict)
        )