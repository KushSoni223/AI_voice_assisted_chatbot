from datetime import datetime
from zoneinfo import ZoneInfo

from langchain_core.tools import tool

@tool
def get_current_datetime(timezone: str) -> str:
    """Get the current date and time for a specified timezone"""

    try:
        current_time = datetime.now(ZoneInfo(timezone))

        return current_time.strftime(
            "%A, %d %B %Y, %I:%M:%S %p %Z"
        )
    except Exception:
        return "I couldn't determine the date and time for that timezone."