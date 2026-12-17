# Phân tích và thiết kế: bán hàng Phúc Long

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thực đơn | Không có | Mỗi món một dòng `TS01 \| Trà sữa Phúc Long \| 55.000đ` | Không có bẫy |
| 2. Bán món | Mã món (`str`, không phân biệt hoa thường, bỏ khoảng trắng hai đầu); số ly (`str`, đổi sang `int`, từ 1 đến 20) | `Đã bán Trà đào. Trong ca: 3 ly` | Bẫy 1: `td02`, ` ts01 ` được chuẩn hóa thành `TD02`, `TS01`, bán bình thường. Mã không có: `Lỗi: Không có món XX99`. Bẫy 2 (0, 21, -1, 2.5, rỗng, chữ): `Lỗi: Số ly phải từ 1 đến 20`, `sales` không đổi |
| 3. Thống kê ca | Không có | Mỗi món đã bán một dòng `Trà đào: 4 ly, 200.000đ` theo thứ tự thực đơn, cuối cùng `Tổng doanh thu: 335.000đ` | Bẫy 3: ca chưa bán thì chỉ in `Tổng doanh thu: 0đ`. Bẫy 4 (nhiều món bằng nhau) không ảnh hưởng chức năng này |
| 4. Món bán chạy nhất | Không có | `Bán chạy nhất: Trà đào (4 ly)`; nhiều món bằng nhau thì liệt kê hết, cách nhau dấu phẩy, theo thứ tự thực đơn | Bẫy 3: `Lỗi: Ca này chưa bán món nào`. Bẫy 4: `Bán chạy nhất: Trà sữa Phúc Long, Trà đào (4 ly)` |
| 5. Thoát | Không có | `Đã chốt ca. Tạm biệt!` rồi dừng vòng lặp | Lựa chọn ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi in lại menu |

Bẫy 5 (ca đông): `sell` chỉ tra và cập nhật dict, không duyệt thực đơn hay danh sách đã bán, nên mỗi lần bán tốn O(1).

## 2. Luồng chương trình

```
sales = {}                      # dict đếm, rỗng mỗi ca
menu  = make_menu()
lặp mãi:
    in menu chính, đọc lựa chọn (bỏ khoảng trắng)
    nếu "1": in từng món của thực đơn
    nếu "2": đọc mã món, đọc số ly
             thử sell(menu, sales, mã, số ly)
                 mã = mã.strip().upper()
                 nếu mã không có trong menu: báo ValueError "Không có món <MÃ>"
                 số ly: thử int(), không được thì báo ValueError "Số ly phải từ 1 đến 20"
                 nếu số ly < 1 hoặc > 20: cũng báo lỗi trên
                 sales[mã] = sales.get(mã, 0) + số ly
                 trả (tên món, sales[mã])
             in "Đã bán <tên>. Trong ca: <n> ly"; bắt ValueError thì in "Lỗi: <thông báo>"
    nếu "3": duyệt thực đơn, món nào có trong sales thì tạo dòng, cộng doanh thu; in các dòng + tổng
    nếu "4": nếu sales rỗng báo lỗi; ngược lại top = max(sales.values()),
             liệt kê món có số ly = top theo thứ tự thực đơn
    nếu "5": in lời chào, thoát vòng lặp
    ngược lại: in "Lựa chọn không hợp lệ..."
```

Lỗi dữ liệu được bắt ngay trong vòng lặp nên chương trình không dừng giữa chừng. Mã món sai được kiểm tra trước, nhưng chương trình vẫn đọc cả hai dòng nhập (mã, số ly) như màn hình mẫu.

## 3. Dict sales sau từng lần bán

Chạy tay theo màn hình mẫu và kịch bản của `kiem_tra.py` (các thao tác xem, thống kê, nhập menu sai không đổi `sales`):

| Lần bán | sales sau lần bán |
|---|---|
| Bắt đầu ca (chọn 1, chọn 4 báo lỗi) | `{}` |
| 1. `td02`, 3 ly (chuẩn hóa thành `TD02`) | `{"TD02": 3}` |
| 2. `XX99`, 1 ly (lỗi: Không có món XX99) | `{"TD02": 3}` (không đổi) |
| 3. `CF03`, 25 ly (lỗi: số ly) | `{"TD02": 3}` (không đổi) |
| 4. `CF03`, 3 ly | `{"TD02": 3, "CF03": 3}` |
| 5. `TD02`, 1 ly | `{"TD02": 4, "CF03": 3}` |

Thống kê lúc này: Trà đào 4 ly 200.000đ, Cà phê sữa 3 ly 135.000đ, tổng 335.000đ; món bán chạy nhất là Trà đào (4 ly).

## 4. So sánh list các lần bán và dict đếm

Gọi n là số lần bán trong ca, m là số món trong thực đơn (ở đây m = 5, cố định), k là số món khác nhau đã bán (k ≤ m).

| | Cách cũ: list các lần bán, cuối ca đếm lại | Cách mới: dict đếm ngay khi bán |
|---|---|---|
| Mỗi lần bán | `append` vào list: O(1) | `sales.get` và gán: O(1) trung bình |
| Thống kê cả ca | Đếm bằng vòng lặp lồng nhau: với mỗi lần bán lại duyệt list để đếm, O(n²) (hoặc O(n·m) nếu đếm theo từng món) | Duyệt thực đơn tra dict: O(m), không phụ thuộc n |
| Món bán chạy nhất | Phải đếm lại: O(n²) | `max` trên giá trị dict O(k) rồi duyệt thực đơn O(m) |
| Bộ nhớ | O(n), lớn dần theo số lần bán | O(k) ≤ O(m), nhỏ và cố định |
| Mã `td02` | Dễ bị đếm thành món khác nếu quên chuẩn hóa | Chuẩn hóa `strip().upper()` ngay khi ghi, khóa luôn là mã in hoa |

Tổng cho cả ca: cách cũ O(n) ghi + O(n²) thống kê; cách mới O(n) ghi + O(m) thống kê. Với ca đông hàng nghìn đến 100.000 lần bán, chi phí thống kê của cách cũ tăng theo bình phương còn cách mới gần như không đổi, nên cách mới đạt yêu cầu "100.000 lần bán trong 2 giây".