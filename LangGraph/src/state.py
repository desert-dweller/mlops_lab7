from typing import Annotated, List, TypedDict
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[List, add_messages]
    current_code: str
    review_status: str # "approved" or "rejected"
    feedback: str
    next_step: str