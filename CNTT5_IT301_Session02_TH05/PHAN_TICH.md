PHÂN TÍCH - VIETTEL TOWER
1. Phân tích đầu vào và đầu ra
parse_time(text)
Đầu vào:
- Chuỗi giờ dạng HH:MM.
- Ví dụ: 08:05.
Đầu ra:
- Số phút tính từ 00:00.
- 08:05 -> 485.
Trường hợp sai:
- 7:05
- 24:00
- 08:60
- 08-30
- ab:cd
- Chuỗi rỗng
Tất cả báo lỗi:
Giờ quẹt thẻ phải có dạng HH:MM từ 00:00 đến 23:59
latest(logs, k)
Đầu vào:
- logs: danh sách nhật ký.
- k: số lượt cần xem.
Đầu ra:
- Danh sách tối đa k lượt mới nhất.
- Lượt mới nhất đứng trước.
- Không làm thay đổi logs.
add_swipe(logs, card, time_text)
Đầu vào:
- card: mã thẻ.
- time_text: giờ dạng HH:MM.
Đầu ra:
- Thêm một lượt vào cuối logs.
- Trả về lượt vừa thêm.
Trường hợp sai:
- Mã thẻ không đúng dạng VT + 4 chữ số.
- Giờ sai định dạng.
- Giờ mới nhỏ hơn giờ của lượt trước.
Nếu sai thì logs phải giữ nguyên.
count_card(logs, card)
Đầu vào:
- logs.
- card cần tìm.
Đầu ra:
- Số lần thẻ đã quẹt.
- Không phân biệt chữ hoa và chữ thường.
busiest_hour(logs)
Đầu vào:
- logs.
Đầu ra:
- Một tuple (giờ, số_lượt).
- Nếu có nhiều giờ cùng số lượt thì chọn giờ sớm hơn.
- Nếu logs rỗng thì trả (None, 0).
benchmark(sizes, number=10)
Đầu vào:
- sizes: danh sách kích thước dữ liệu.
- number: số lần đo cho mỗi kích thước.
Đầu ra:
- Danh sách các tuple (n, ms_đếm, ms_giờ_đông_nhất).
2. Luồng xử lý
parse_time
Nhận chuỗi HH:MM
    |
Cắt khoảng trắng đầu/cuối
    |
Kiểm tra độ dài và dấu ':'
    |
Kiểm tra hai phần là chữ số
    |
Đổi sang giờ và phút
    |
Kiểm tra 0 <= giờ <= 23 và 0 <= phút <= 59
    |
Trả về giờ * 60 + phút
latest
Nhận logs và k
    |
Nếu k lớn hơn số lượt thì lấy toàn bộ
    |
Duyệt từ phần tử cuối về đầu
    |
Lấy tối đa k lượt
    |
Trả về danh sách
add_swipe
Chuẩn hóa mã thẻ
    |
Kiểm tra VT + 4 chữ số
    |
Parse giờ
    |
Nếu có lượt trước và giờ mới nhỏ hơn giờ trước
    -> Báo lỗi
    |
Thêm vào cuối logs
    |
Trả về lượt mới
count_card
Nhận logs và mã thẻ
    |
Duyệt từng lượt
    |
Nếu mã thẻ trùng thì tăng đếm
    |
Trả về số đếm
busiest_hour
Tạo 24 bộ đếm
    |
Duyệt từng lượt
    |
Tính giờ = số phút // 60
    |
Tăng bộ đếm của giờ
    |
Duyệt 24 giờ để tìm giờ có số lượt lớn nhất
    |
Nếu bằng nhau giữ giờ sớm hơn
    |
Trả về (giờ, số_lượt)
3. Độ phức tạp
Chức năng	Thời gian	Bộ nhớ phụ
latest(logs, k)	O(k)	O(k)
add_swipe(logs, card, time_text)	O(1)	O(1)
count_card(logs, card)	O(n)	O(1)
busiest_hour(logs)	O(n)	O(1)


Trong bảng:
- n là số lượt quẹt.
- k là số lượt cần xem.
latest
Chỉ duyệt tối đa k phần tử từ cuối danh sách nên thời gian là O(k).

Hàm tạo danh sách kết quả nên bộ nhớ phụ là O(k).
add_swipe
Thêm một phần tử vào cuối list có thời gian trung bình O(1).

Không tạo dữ liệu phụ phụ thuộc vào n nên bộ nhớ phụ O(1).
count_card
Phải kiểm tra từng lượt để biết có bao nhiêu lượt của thẻ cần tìm.

Do đó thời gian O(n).

Chỉ dùng một biến đếm nên bộ nhớ phụ O(1).
busiest_hour
Chỉ có 24 giờ trong ngày nên tạo list 24 bộ đếm.

Duyệt n lượt để đếm và sau đó duyệt 24 giờ.

Tổng thời gian O(n + 24), coi 24 là hằng số nên là O(n).

Bộ nhớ phụ là O(24) = O(1), không tăng theo số lượt.
4. Benchmark
Chạy:
python main.py
Sau đó chọn:
4
Kết quả benchmark phụ thuộc máy tính và lúc chạy, vì vậy không nên ghi cùng một con số cho mọi máy.

Bảng ghi kết quả máy của mình:
n	đếm lượt một thẻ (ms)	giờ đông nhất (ms)	ratio so với n trước
20000	...	...	-
40000	...	...	...
80000	...	...	...


Phiên bản Python: ghi phiên bản Python của máy.

Có thể kiểm tra bằng lệnh:
python --version
5. Nhận xét benchmark
Khi n tăng gấp đôi, thời gian chạy thường có xu hướng tăng gần gấp đôi vì cả count_card và busiest_hour đều phải duyệt qua n phần tử.

Tuy nhiên kết quả thực tế không nhất thiết bằng đúng 2 lần. Nguyên nhân có thể là CPU, bộ nhớ, cache, hệ điều hành, tiến trình khác đang chạy và sai số của việc đo thời gian.

Kết quả benchmark ủng hộ cho độ phức tạp O(n), nhưng không nên kết luận O(n) chỉ từ một lần chạy. Cần nhiều kích thước dữ liệu và nhiều lần đo để có nhận xét đáng tin cậy hơn.
6. Các trường hợp biên
- Logs rỗng: busiest_hour([]) trả (None, 0).
- k lớn hơn số lượt: hiển thị tất cả lượt.
- k không phải số nguyên dương: báo lỗi và quay lại menu.
- Mã thẻ viết thường: được chuẩn hóa thành chữ hoa.
- Giờ mới bằng giờ cuối: được phép thêm.
- Giờ mới nhỏ hơn giờ cuối: không được thêm.
- Lựa chọn menu sai: không kết thúc chương trình.