
from app.agent.graph import build_graph


class AgentService:
    def __init__(self):
        self.graph = build_graph()

    
    def get_response(
        self,
        user_input: str,
        thread_id: str = "voice_assistant"
    ) -> str:

        result = self.graph.invoke(
            {
                "user_input": user_input,
                "assistant_response": "",
                "messages": []
            },
            config={
                "configurable": {
                    "thread_id": thread_id
                }
            }
        )

        last_message = result["messages"][-1]
        content = last_message.content

        if isinstance(content, str):
            return content

        if isinstance(content, list):
            text_parts = []

            for block in content:
                if isinstance(block, dict):
                    text = block.get("text")

                    if isinstance(text, str):
                        text_parts.append(text)

            return "\n".join(text_parts).strip()

        return str(content)
