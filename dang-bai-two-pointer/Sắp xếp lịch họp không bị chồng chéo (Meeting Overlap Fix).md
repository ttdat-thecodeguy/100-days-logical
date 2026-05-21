<!-- Mô tả:
Bạn có danh sách các cuộc họp với thời gian bắt đầu và kết thúc.

Yêu cầu:

Xóa ít cuộc họp nhất để không còn overlap
Trả về số cuộc họp còn lại tối đa không trùng lịch

Input:

intervals[] = [start, end]

Output:

Số cuộc họp tối đa không bị overlap

Gợi ý Two Pointer:

Sort theo end time
Dùng pointer để chọn greedy interval

Ràng buộc:

O(n log n) -->