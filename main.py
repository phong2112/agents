import os
from graph import build_graph

def main():
    print("Khởi động Hệ Thống Multi-Agent với Gemini...")
    app = build_graph()
    
    # Yêu cầu đầu vào (Bạn có thể thay đổi yêu cầu ở đây)
    initial_state = {
        "human_request": "Xây dựng hệ thống website đặt lịch sân thể thao (bóng đá, cầu lông, tennis...) tương tự như Alobo. Yêu cầu có các tính năng chính: 1. Xem danh sách sân, 2. Xem lịch trống của từng sân theo ngày/giờ, 3. Đặt lịch sân. Cần có giao diện UI/UX đẹp mắt, hiện đại, màu xanh lá thể thao, và hỗ trợ Responsive.",
        "messages": [],
        "source_code": {}
    }
    
    print("Bắt đầu thực thi luồng đồ thị:")
    print("-" * 40)
    
    # Biến lưu trữ trạng thái cuối cùng
    final_state = None
    
    # Thư mục lưu kết quả
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    for output in app.stream(initial_state):
        for key, value in output.items():
            print(f"Node '{key}' đã thực thi xong.")
            
            # Lưu ngay lập tức các file để tránh mất dữ liệu khi crash
            if "prd_document" in value:
                with open(os.path.join(output_dir, "PRD.md"), "w", encoding="utf-8") as f:
                    f.write(value["prd_document"])
            if "architecture_document" in value:
                with open(os.path.join(output_dir, "Architecture.md"), "w", encoding="utf-8") as f:
                    f.write(value["architecture_document"])
            if "design_document" in value:
                with open(os.path.join(output_dir, "Design.md"), "w", encoding="utf-8") as f:
                    f.write(value["design_document"])
            if "source_code" in value and value["source_code"]:
                base_dir = os.path.abspath(output_dir)
                for filename, code in value["source_code"].items():
                    # Bảo mật: Ngăn chặn Path Traversal (vd: filename = "../main.py")
                    safe_filename = filename.lstrip("/\\").replace("..", "")
                    file_path = os.path.abspath(os.path.join(base_dir, safe_filename))
                    
                    if file_path.startswith(base_dir):
                        os.makedirs(os.path.dirname(file_path), exist_ok=True)
                        with open(file_path, "w", encoding="utf-8") as f:
                            f.write(code)
                        
    print("-" * 40)
    print(f"Hoàn tất quy trình! Toàn bộ kết quả đã được lưu tại thư mục: {os.path.abspath(output_dir)}")

if __name__ == "__main__":
    main()
