from langgraph.graph import StateGraph, END
from agent_state import AgentState
from nodes import pm_node, architect_node, designer_node, dev_node, qa_node, devops_node

def build_graph():
    # 1. Khởi tạo Graph với trạng thái AgentState
    workflow = StateGraph(AgentState)

    # 2. Thêm các Nodes (các Agent)
    workflow.add_node("pm", pm_node)
    workflow.add_node("architect", architect_node)
    workflow.add_node("designer", designer_node)
    workflow.add_node("developer", dev_node)
    workflow.add_node("qa", qa_node)
    workflow.add_node("devops", devops_node)

    # 3. Định nghĩa các đường nối (Edges)
    workflow.set_entry_point("pm")
    workflow.add_edge("pm", "architect")
    workflow.add_edge("architect", "designer")
    workflow.add_edge("designer", "developer")
    workflow.add_edge("developer", "qa")
    
    # QA Conditional logic
    def check_qa(state: AgentState):
        if state.get("test_passed"):
            return "pass"
        return "fail"
        
    workflow.add_conditional_edges(
        "qa",
        check_qa,
        {
            "pass": "devops",
            "fail": "developer" # Trả lại cho Dev nếu test xịt
        }
    )
    
    workflow.add_edge("devops", END)

    # 4. Biên dịch đồ thị (Compile)
    # Tạm thời chưa gắn Checkpointer, test luồng cơ bản trước
    app = workflow.compile()
    return app
