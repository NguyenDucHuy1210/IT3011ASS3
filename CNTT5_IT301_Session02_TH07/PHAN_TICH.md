PHÂN TÍCH VNPAY RECONCILIATION
1. Mục tiêu
Module có hai cách đối soát:
- Giải pháp 1: duyệt từng giao dịch của sổ hệ thống và tìm tuyến tính trong sổ ngân hàng.
- Giải pháp 2: chuyển hai sổ thành dictionary theo mã giao dịch rồi tra cứu bằng mã.
Cả hai giải pháp đều trả về cùng một dạng kết quả:
1. Giao dịch chỉ có ở hệ thống.
2. Giao dịch chỉ có ở ngân hàng.
3. Giao dịch có ở cả hai nhưng lệch số tiền.
Kết quả được sắp xếp mã tăng dần.
2. Độ phức tạp
Giải pháp 1
Với mỗi giao dịch của hệ thống, giải pháp 1 có thể phải duyệt toàn bộ sổ ngân hàng để tìm mã.

Nếu có n giao dịch ở mỗi sổ:

n x n = O(n²)

Phần tìm các giao dịch chỉ có ở ngân hàng cũng có thể tiếp tục phải duyệt tuyến tính, nên tổng thể vẫn là O(n²).

Đây là nguyên nhân giải pháp 1 tăng thời gian rất nhanh khi số giao dịch tăng.
Giải pháp 2
Giải pháp 2 tạo dictionary:
- Tạo dictionary cho sổ hệ thống: O(n)
- Tạo dictionary cho sổ ngân hàng: O(n)
- Duyệt để đối chiếu: O(n)
- Sắp xếp kết quả: O(k log k), với k là số kết quả cần in
Phần đối chiếu chính có độ phức tạp gần O(n).

Vì vậy, với dữ liệu lớn, giải pháp 2 tốt hơn rất nhiều so với O(n²).
3. Vì sao hai sổ khác thứ tự vẫn đối soát đúng?
Không dùng vị trí của giao dịch để so sánh.

Ví dụ:
- Hệ thống: VP1001, VP1002, VP1003
- Ngân hàng: VP1003, VP1001, VP1002
Dictionary của giải pháp 2 lưu mã làm key, nên VP1001 vẫn được tìm thấy dù nằm ở vị trí khác.
4. Không làm thay đổi dữ liệu gốc
Hai hàm reconcile_v1 và reconcile_v2 chỉ đọc dữ liệu từ hai sổ.

Các kết quả được tạo thành list mới. Vì vậy thứ tự và nội dung của hai sổ ban đầu không bị thay đổi.
5. Phân tích benchmark
Chương trình dùng timeit để đo riêng thời gian chạy của hai hàm với:
- n = 1.000
- n = 2.000
- n = 4.000
Tỉ lệ ở mỗi dòng được tính bằng:

thời gian n hiện tại / thời gian n trước đó

Ví dụ nếu n tăng từ 1.000 lên 2.000:
- Giải pháp 1 gần x4 là dấu hiệu phù hợp với O(n²).
- Giải pháp 2 gần x2 là dấu hiệu phù hợp với O(n).
Số đo thực tế phụ thuộc máy chạy, Python và tải hệ thống. Vì vậy không nên yêu cầu kết quả benchmark giống tuyệt đối bảng mẫu.
6. Kết luận
Giải pháp 1 phù hợp với dữ liệu nhỏ nhưng không phù hợp khi số giao dịch tăng lên hàng trăm nghìn vì số lần so sánh tăng theo bình phương.

Giải pháp 2 sử dụng dictionary để tra cứu theo mã giao dịch. Đây là lựa chọn phù hợp cho hệ thống đối soát cuối ngày vì tốc độ tăng tốt hơn theo kích thước dữ liệu.

Với yêu cầu xử lý 100.000 giao dịch trong 2 giây, giải pháp 2 là hướng được chọn. Benchmark nên được chạy trên chính máy triển khai để xác nhận ngưỡng 2 giây trong môi trường thực tế.