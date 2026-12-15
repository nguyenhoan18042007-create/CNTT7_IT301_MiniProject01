# Phân tích phần được dùng AI

- Hai hàng FIFO tách riêng xe ưu tiên và xe thường. Dùng hàng liên kết để gọi xe O(1) và giữ thứ tự đến. Mảng dùng pop(0) phải dịch các phần tử còn lại. Xe đến và rời hàng tốn O(n) do kiểm tra trùng hoặc tìm biển số.
- Bộ đếm ưu tiên cho xe thường một lượt sau ba lượt ưu tiên liên tiếp khi hàng thường có xe. deque(maxlen=5) giữ năm xe vừa gọi, thêm O(1) và tự bỏ xe cũ nhất.
- Tính tiền bằng đệ quy theo chỉ số bậc. Với b bậc được dùng, chi phí thời gian và ngăn xếp là O(b).
- Xem lịch sử hàng chờ tốn O(n) để tạo danh sách hiển thị. Lọc phiên đã xong tốn O(n) thời gian và tối đa O(n) bộ nhớ kết quả.
- Đo hiệu năng chuẩn bị ba hàng trước khi bấm giờ. Khi lấy hết n phần tử, list.pop(0) có tổng chi phí O(n²), còn hàng liên kết và deque là O(n). Số đo thực tế cần chạy sau khi cài đặt LinkedQueue.
- Phân tích ba hàm thống kê và dữ liệu thử được ghi trong NHAT_KY_AI.md.
