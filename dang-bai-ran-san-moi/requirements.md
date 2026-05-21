<!-- 🎮 REQUIREMENTS – Học đồ họa Python làm game Rắn săn mồi
1. Mục tiêu dự án

Xây dựng một game “Rắn săn mồi” đơn giản bằng Python, có các chức năng:

Điều khiển rắn di chuyển
Ăn mồi và tăng độ dài
Tính điểm
Game over khi va chạm
2. Công nghệ sử dụng
Ngôn ngữ: Python 3.x
Thư viện đồ họa:
Pygame
IDE gợi ý: VS Code / PyCharm
3. Kiến thức cần học trước
3.1 Python cơ bản
Biến, kiểu dữ liệu (int, list, tuple)
Câu điều kiện (if/else)
Vòng lặp (while, for)
Hàm (function)
Xử lý thời gian cơ bản
3.2 Kiến thức nâng cao nhẹ
List để lưu thân rắn
Xử lý tọa độ (x, y)
Random (tạo thức ăn)
OOP cơ bản (optional nhưng nên học)

4. Kiến thức về game development

4.1 Pygame fundamentals
Khởi tạo game window
Game loop (vòng lặp chính)
Event handling (phím điều khiển)
Render hình (rectangle, surface)
FPS control (clock.tick)

4.2 Game logic

Di chuyển theo grid (ô vuông)
Cơ chế “đầu rắn + thân rắn”
Random spawn food
Collision detection:
Đụng tường
Đụng chính mình
Ăn thức ăn

5. Functional Requirements (chức năng)

FR1 – Điều khiển rắn
Người chơi dùng phím:
↑ ↓ ← →
Rắn di chuyển liên tục theo hướng hiện tại
FR2 – Sinh mồi
Mồi xuất hiện ngẫu nhiên trên màn hình
Không trùng với thân rắn
FR3 – Ăn mồi
Khi đầu rắn chạm mồi:
Rắn dài thêm 1 đốt
Tăng điểm +1
Sinh mồi mới
FR4 – Game Over
Kết thúc khi:
Rắn đụng tường
Rắn tự cắn vào thân
FR5 – Điểm số
Hiển thị điểm hiện tại
Có thể hiển thị “High Score” (nâng cao)

6. Non-Functional Requirements

FPS ổn định (30–60 FPS)
Game chạy mượt không lag
Code dễ đọc, chia module rõ ràng
Có thể mở rộng (level, speed tăng dần)
7. Kiến trúc gợi ý

Bạn nên chia code như sau:

main.py        -> vòng lặp game
snake.py       -> logic rắn
food.py        -> logic thức ăn
game.py        -> điều khiển game
config.py      -> cấu hình (size, speed)
8. Roadmap học (rất quan trọng)
Giai đoạn 1: Python cơ bản (1–3 ngày)
Syntax + list + function
Giai đoạn 2: Pygame cơ bản (2–3 ngày)
Tạo cửa sổ
Vẽ hình
Bắt phím

Giai đoạn 3: Game Snake (3–5 ngày)

Di chuyển rắn
Spawn food
Collision
Giai đoạn 4: Nâng cao (tuỳ chọn)
Tăng tốc theo điểm
Menu start/restart
Sound effect -->