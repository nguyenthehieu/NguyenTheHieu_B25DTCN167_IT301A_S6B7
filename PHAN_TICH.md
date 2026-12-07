## 1. Phân tích lỗi pop()

### a. Chạy tay pop(0) với giỏ ["A", "B", "C"]

Ban đầu:
- _data = ["A", "B", "C"]
- _size = 3

Thực hiện vòng lặp dịch phần tử:

| Lần | j | Thao tác | _data |
|---|---|---|---|
| 1 | 0 | data[0] = data[1] | ["B", "B", "C"] |
| 2 | 1 | data[1] = data[2] | ["B", "C", "C"] |

Sau vòng dịch của code cũ:
- _data = ["B", "C", "C"]
- _size = 3

Lỗi: Chương trình chưa giảm _size và chưa đặt ô cuối về None.

Cần bổ sung:
- self._size -= 1
- self._data[self._size] = None

Kết quả đúng:
- _data = ["B", "C", None]
- _size = 2

### b. Vì sao pop() đầu tiên vẫn còn "Chè"?

Khi gọi pop() mặc định, index = -1 được chuyển thành 4.
Chương trình lấy đúng giá trị "Chè" và trả về.
Tuy nhiên, vì xóa phần tử cuối không cần dịch phần tử nào nên vòng lặp không chạy.
Code cũ không giảm _size, vì vậy "Chè" vẫn nằm trong _data và vẫn được tính là phần tử của giỏ.

## 2. Phân tích lỗi remove()

### a. Chạy tay remove("Trà đá")

Giỏ sau hai lần pop của code cũ: ["Trà đá", "Bánh mì", "Trà đá", "Chè", "Chè"]

Ban đầu:
- _size = 5

| j | So sánh | Thao tác | _size | _data |
|---|---|---|---|---|
| 0 | Trà đá == Trà đá | pop(0) | 5 | ["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"] |
| 1 | Trà đá == Trà đá | pop(1) | 5 | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] |
| 2 | Chè != Trà đá | Không xóa | 5 | Không đổi |
| 3 | Chè != Trà đá | Không xóa | 5 | Không đổi |
| 4 | Chè != Trà đá | Không xóa | 5 | Không đổi |

Kết quả:
- checks = 5
- _size = 5
- _data = ["Bánh mì", "Chè", "Chè", "Chè", "Chè"]

Nguyên nhân:
- pop() không giảm _size nên phần tử vẫn còn trong giỏ.
- remove() không có return hoặc break sau khi tìm thấy món.
- Vòng lặp tiếp tục kiểm tra các phần tử phía sau.

### b. Vì sao phải dừng sau lần khớp đầu tiên?

Sau khi sửa pop(), nếu remove() vẫn không dừng:

Ví dụ giỏ:
["Trà đá", "Trà đá", "Bánh mì"]

Khi j = 0, chương trình xóa "Trà đá" đầu tiên.

Giỏ lúc này:
["Trà đá", "Bánh mì"]

Phần tử "Trà đá" thứ hai được dịch lên vị trí 0.

Nhưng j tiếp tục tăng lên 1 nên bỏ qua phần tử vừa dịch lên.

Kết quả sai: Giỏ vẫn còn một ly "Trà đá".

Cách sửa: Gọi pop(j) rồi return ngay để chỉ xóa lần xuất hiện đầu tiên.

## 3. Đếm checks, moves và độ phức tạp

Gọi n là số món trong giỏ ban đầu.

| Trường hợp | checks | moves | Big-O |
|---|---:|---:|---|
| Món ở đầu | 1 | n - 1 | O(n) |
| Món ở cuối | n | 0 | O(n) |
| Không có món | n | 0 | O(n) |

Giải thích:
- checks đếm số lần so sánh món với value.
- moves đếm số tham chiếu được dịch sang trái.
- Món ở đầu chỉ cần 1 lần so sánh nhưng phải dịch n - 1 phần tử.
- Món ở cuối cần kiểm tra n phần tử nhưng không cần dịch.
- Không tìm thấy món thì phải kiểm tra toàn bộ giỏ.

Kết luận: remove() có độ phức tạp thời gian O(n), trong đó n là số món trong giỏ.

## 4. Các trường hợp kiểm thử

### Test 1: Giỏ có một món

Dữ liệu:
["Phở bò"]

Thao tác:
pop()

Kết quả mong đợi:
- Giá trị trả về: "Phở bò"
- Giỏ: []
- Số món: 0

### Test 2: Pop trên giỏ rỗng

Dữ liệu:
[]

Thao tác:
pop()

Kết quả mong đợi:
- Chương trình báo IndexError.
- Không có phần tử nào bị thay đổi.

### Test 3: Hai món trùng liền nhau

Dữ liệu:
["Trà đá", "Trà đá", "Bánh mì"]

Thao tác:
remove("Trà đá")

Kết quả mong đợi:
["Trà đá", "Bánh mì"]

Chỉ xóa lần xuất hiện đầu tiên.

### Test 4: Bỏ món không có trong giỏ

Dữ liệu:
["Phở bò", "Bánh mì"]

Thao tác:
remove("Cơm tấm")

Kết quả mong đợi:
- Báo ValueError.
- Thông báo: "không tìm thấy món".
- Giỏ giữ nguyên.

## 5. Kết luận

Bài tập có hai lỗi chính là quên giảm kích thước mảng sau khi pop() và quên dừng vòng lặp sau khi remove() tìm thấy phần tử.

Sau khi sửa:
- pop() xóa đúng phần tử và giải phóng ô cuối bằng None.
- remove() chỉ xóa lần xuất hiện đầu tiên.
- Chỉ số và số lượng phần tử luôn được cập nhật chính xác.
- Chương trình xử lý đúng trường hợp không tìm thấy món.
