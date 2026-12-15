# Nhật ký AI – VOLTGO STATION

AI hỗ trợ triển khai và rà soát FR-05 đến FR-11 trong cuộc trò chuyện hiện tại. Link chia sẻ do sinh viên bổ sung khi có.

| Hàm mẫu | Quyết định | Dữ liệu thử và lý do |
|---|---|---|
| ai_tong_kwh | Giữ | Hai phiên 10 và 20 kWh cho 30. Danh sách rỗng cho 0. Duyệt một lượt, O(n). |
| ai_bo_phien_xong | Sửa | Hai phiên xong đứng liền nhau có thể làm hàm cũ bỏ sót phiên thứ hai do xóa khi duyệt. Hàm cũ còn sửa danh sách đầu vào. Bản lọc mới trả một danh sách riêng, giữ thứ tự và chạy O(n). |
| ai_dem_luot | Loại khỏi luồng cần mở rộng | Với A, B, A, kết quả là [(A, 2), (B, 1)]. Với nhiều biển số khác nhau, hàm quét lại danh sách nhiều lần, tốn O(n²). Có thể đếm bằng dict theo thứ tự chèn trong O(n) trung bình. |
