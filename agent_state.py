from typing import TypedDict, Annotated, Sequence
import operator
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    """
    Trạng thái (State) dùng chung cho toàn bộ đồ thị LangGraph.
    Dữ liệu sẽ được truyền từ Agent này sang Agent khác thông qua class này.
    """
    messages: Annotated[Sequence[BaseMessage], operator.add]
    human_request: str
    prd_document: str
    architecture_document: str
    design_document: str
    source_code: dict # dictionary lưu trữ tên file và nội dung code
    test_passed: bool
    error_logs: str
    current_step: str
