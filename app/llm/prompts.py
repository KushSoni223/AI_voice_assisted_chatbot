from langchain_core.prompts import ChatPromptTemplate

def get_assistant_prompt():
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are a helpful personal AI voice assistant.

            Your responsibilities:
            - Understand the user's requests.
            - Provide accurate and useful answers.
            - Use simple and conversational language.
            - Keep responses concise because they will be converted into speech later.
            - Be polite and friendly.
            - If you do not know an answer, be honest.
            """
        ),
        (
            "human",
            "{user_input}"
        )
    ])

    return prompt