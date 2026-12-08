
from langchain_core.messages import HumanMessage

from app.services.assistant_service import AssistantService
from app.agent.tools import available_tools

from langgraph.prebuilt import ToolNode


assistant_service = AssistantService()

llm_with_tools = assistant_service.model.bind_tools(
    available_tools
)

tool_executor = ToolNode(available_tools)


def prepare_message(state):

    return {
        "messages": [
            HumanMessage(content=state["user_input"])
        ]
    }


def llm_node(state):

    print("\nGemini is processing your request...")

    response = llm_with_tools.invoke(
        state["messages"]
    )

    return {
        "messages": [response]
    }


def tool_node(state):

    print("\nExecuting selected tool...")

    return tool_executor.invoke(state)
