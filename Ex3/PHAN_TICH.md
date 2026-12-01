Phân tích và thiết kế: khung giờ cao điểm
1. Input / Output
Hàm	Đầu vào (kiểu dữ liệu)	     Trả về khi hợp lệ	         Trả về trong các bẫy
parse_hour(text)			     Một chuỗi giờ               Giờ dạng số nguyên; sai thì None
count_by_hour(times)			 Danh sách các chuỗi giờ     List 24 ô đếm và số dòng lỗi
peak_hour_message(times)		 Danh sách các chuỗi giờ     Thông báo giờ cao điểm
2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử
Giờ	  Số đơn
9     1
13    1
20    3
21    1
3. Các bước kiểm tra trong parse_hour
bỏ khoảng trắng, kiểm tra độ dài bằng 5, kiểm tra dấu :, kiểm tra các ký tự còn lại là số, đổi sang số nguyên, rồi kiểm tra giờ 0..23 và phút 0..59
4. Mã giả của peak_hour_message
Đếm số đơn ở 24 ô
Nếu tổng số đơn bằng 0 thì báo chưa có đơn hợp lệ
peak = 0
Duyệt giờ từ 1 đến 23:
    nếu số đơn lớn hơn peak thì cập nhật peak
Trả về thông báo

Dùng > thay vì >=, nên khi bằng nhau giờ sớm hơn được giữ lại
5. Độ phức tạp
Hàm	                   Thời gian	Bộ nhớ phụ
parse_hour		       O(1)          O(1)
count_by_hour		   O(n)          O(1)
peak_hour_message	   O(n)          O(1)
So với cách lưu tất cả các giờ rồi sắp xếp: cách đó cần O(n log n) thời gian và O(n) bộ nhớ. Cách 24 ô đếm không cần sắp xếp nên hiệu quả hơn

6. Thêm khung giờ vắng nhất
Cần duyệt 24 ô đếm, bỏ qua các ô bằng 0 và chọn ô có số đơn nhỏ nhất. Nếu có nhiều giờ bằng nhau thì chọn giờ sớm hơn.
Chỉ thêm một vòng lặp tối đa 24 phần tử nên độ phức tạp theo n vẫn là O(n) thời gian và O(1) bộ nhớ phụ