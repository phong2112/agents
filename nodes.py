import os
import json
import time
import re
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from agent_state import AgentState

# Load API Key từ file .env
load_dotenv()

# Khởi tạo mô hình Groq (siêu nhanh)
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2)

def pm_node(state: AgentState):
    """Product Manager Agent: Nhận yêu cầu và tạo PRD"""
    print("--- PM AGENT: Đang phân tích yêu cầu bằng Gemini ---")
    request = state.get("human_request", "")
    
    prompt = f"""Bạn là một Product Manager xuất sắc.
    Dựa trên yêu cầu của người dùng: "{request}"
    Hãy viết một bản Product Requirement Document (PRD) ngắn gọn dạng Markdown bao gồm:
    1. Mục tiêu sản phẩm
    2. Các tính năng chính (Core Features)
    3. User Stories cơ bản.
    Chỉ trả về nội dung Markdown, không giải thích gì thêm."""
    
    time.sleep(12) # Tránh lỗi giới hạn Token Per Minute (TPM) của Groq
    response = llm.invoke([HumanMessage(content=prompt)])
    prd = response.content
    return {"prd_document": prd, "current_step": "pm_done"}

def architect_node(state: AgentState):
    """Architect Agent: Thiết kế hệ thống"""
    print("--- ARCHITECT AGENT: Đang thiết kế kiến trúc bằng Gemini ---")
    prd = state.get("prd_document", "")
    
    prompt = f"""Bạn là một Software Architect xuất sắc.
    Đây là tài liệu PRD:
    {prd}
    
    Hãy thiết kế kiến trúc hệ thống (System Architecture) dạng Markdown bao gồm:
    1. Cấu trúc thư mục dự kiến
    2. Công nghệ (Tech Stack) sử dụng
    3. Thiết kế Database hoặc API cơ bản.
    Chỉ trả về nội dung Markdown, không giải thích gì thêm."""
    
    time.sleep(12)
    response = llm.invoke([HumanMessage(content=prompt)])
    arch_doc = response.content
    return {"architecture_document": arch_doc, "current_step": "arch_done"}

def designer_node(state: AgentState):
    """UI/UX Designer Agent: Thiết kế giao diện và Style Guide"""
    print("--- DESIGNER AGENT: Đang thiết kế UI/UX bằng Gemini ---")
    prd = state.get("prd_document", "")
    
    prompt = f"""Bạn là một UI/UX Designer xuất sắc.
    Dựa trên PRD sau:
    {prd}
    
    Hãy viết một bản Design System & UI Prototype (định dạng Markdown) bao gồm:
    1. Color Palette (Mã màu HEX chủ đạo, màu nền, màu text, màu nhấn).
    2. Typography (Kích thước font px, line-height, font-family).
    3. Spacing & Components (Kích thước button, padding, margin px).
    4. Mô tả Prototype (Bố cục các màn hình chính).
    Chỉ trả về nội dung Markdown, không giải thích gì thêm."""
    
    time.sleep(12)
    response = llm.invoke([HumanMessage(content=prompt)])
    design_doc = response.content
    return {"design_document": design_doc, "current_step": "designer_done"}

def dev_node(state: AgentState):
    """Developer Agent: Viết code"""
    print("--- DEV AGENT: Đang viết code bằng Gemini ---")
    prd = state.get("prd_document", "")
    arch_doc = state.get("architecture_document", "")
    design_doc = state.get("design_document", "")
    error_logs = state.get("error_logs", "")
    
    prompt = f"""Bạn là một Senior Developer.
    Dựa trên PRD:\n{prd}\n\nKiến trúc:\n{arch_doc}\n\nVà Bản thiết kế UI/UX:\n{design_doc}\n
    """
    
    if error_logs:
        prompt += f"\nLƯU Ý: Lần chạy trước đã có lỗi, hãy sửa nó:\n{error_logs}\n"
        
    prompt += """
    Hãy viết mã nguồn. Lưu ý quan trọng: Trình bày code dưới định dạng Markdown, mỗi file bắt đầu bằng header ### Tên_File, theo sau là code block.
    Ví dụ:
    ### index.html
    ```html
    nội dung code...
    ```
    ### style.css
    ```css
    nội dung code...
    ```
    Tuyệt đối không dùng định dạng JSON.
    """
    
    time.sleep(12)
    response = llm.invoke([HumanMessage(content=prompt)])
    content = response.content.strip()
    
    code_dict = {}
    # Cải tiến Regex: Bắt tên file linh hoạt hơn và tránh lỗi khoảng trắng
    pattern = r"###\s*([^\n]+)\n.*?```[^\n]*\n(.*?)```"
    matches = re.finditer(pattern, content, re.DOTALL)
    for match in matches:
        filename = match.group(1).strip()
        code_content = match.group(2).strip()
        # Loại bỏ các ký tự nguy hiểm trong tên file
        filename = filename.lstrip("/\\").replace("..", "")
        if filename:
            code_dict[filename] = code_content
        
    if not code_dict:
        code_dict = {"main_fallback.txt": content}
        
    return {"source_code": code_dict, "current_step": "dev_done"}

def qa_node(state: AgentState):
    """QA Agent: Review code tĩnh bằng Gemini"""
    print("--- QA AGENT: Đang kiểm thử tĩnh bằng Gemini ---")
    code = state.get("source_code", {})
    
    prompt = f"""Bạn là một QA Engineer khắt khe.
    Hãy kiểm tra mã nguồn sau xem có lỗi cú pháp, import sai, hay thiếu file logic nào không:
    {json.dumps(code, indent=2, ensure_ascii=False)}
    
    Nếu mã nguồn TỐT, trả về chữ: PASS
    Nếu mã nguồn LỖI, trả về chữ: FAIL kèm theo lý do chi tiết để Developer sửa.
    Không nói gì thêm."""
    
    time.sleep(12)
    response = llm.invoke([HumanMessage(content=prompt)])
    review = response.content.strip()
    
    # Cải tiến: Chỉ cần chữ PASS xuất hiện ở đầu câu trả lời (bỏ qua case sensitivity và ký tự thừa)
    if "PASS" in review[:15].upper():
        print("-> QA Phê duyệt: PASS")
        return {"test_passed": True, "error_logs": "", "current_step": "qa_done"}
    else:
        print(f"-> QA Từ chối: FAIL. Yêu cầu làm lại.")
        return {"test_passed": False, "error_logs": review, "current_step": "qa_failed"}

def devops_node(state: AgentState):
    """DevOps Agent: Viết Dockerfile"""
    print("--- DEVOPS AGENT: Đang viết cấu hình Docker bằng Gemini ---")
    code = state.get("source_code", {})
    
    prompt = f"""Bạn là một DevOps Engineer.
    Đây là mã nguồn:
    {json.dumps(code, indent=2, ensure_ascii=False)}
    
    Hãy viết một file Dockerfile cơ bản nhất.
    Chỉ trả về nội dung Dockerfile, không dùng markdown format (```).
    """
    
    time.sleep(12)
    response = llm.invoke([HumanMessage(content=prompt)])
    dockerfile_content = response.content.strip()
    
    code["Dockerfile"] = dockerfile_content
    return {"source_code": code, "current_step": "devops_done"}
