from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class AssistantState(TypedDict):
    user_input: str
    assistant_response: str
    messages: Annotated[list[BaseMessage], add_messages]