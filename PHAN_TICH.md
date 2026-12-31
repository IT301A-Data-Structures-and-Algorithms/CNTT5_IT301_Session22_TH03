# Phân tích và thiết kế: khung giờ đông chuyến của Be

`trips` là list số chuyến theo giờ, `n = len(trips)`. Khung `k` giờ bắt đầu ở giờ `s` gồm các giờ `s` đến `s + k - 1`.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số chuyến | Không | 24 dòng `<giờ>h: <số> chuyến`, rồi `Có 24 giờ` | Không |
| 2. Khung đông nhất | `k` (số nguyên 1-24) | `Đông nhất: <khung>, <tổng> chuyến` | `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` |
| 3. Khung vắng nhất | `k` (số nguyên 1-24) | `Vắng nhất: <khung>, <tổng> chuyến` | Như trên |
| 4. Trung bình trượt | `k` (số nguyên 1-24) | `Trung bình trượt <k> giờ (<m> khung): <các giá trị>` | Như trên |
| 5. Thoát | Không | `Tạm biệt!` | Không |
| Menu sai | Chuỗi khác `1`-`5` | Không | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

**Trong từng bẫy:**

| Bẫy | Input | Output |
|---|---|---|
| 1. Bằng nhau | Đông nhất, `k = 1` | `Đông nhất: 8h-8h, 510 chuyến` (không phải `18h-18h`) |
| 2. Khung một giờ | Trung bình trượt, `k = 1` | 24 khung, mỗi giá trị là số chuyến của một giờ |
| 2. Khung cả ngày | Vắng nhất, `k = 24` | `Vắng nhất: 0h-23h, 5550 chuyến` (chỉ có một khung) |
| 3. Số giờ sai (chương trình) | `0`, `25`, `abc`, bỏ trống | `Lỗi: Số giờ phải là số nguyên từ 1 đến 24`, quay lại menu |
| 3. Số giờ sai (hàm) | `k = 0`, `k = -3`, `k = 25` | `window_sums`, `moving_average` trả `[]`; `busiest`, `quietest` trả `None` |
| 4. Dữ liệu gốc | Mọi chức năng | `trips` không đổi, vì các hàm chỉ đọc `trips` |
| 5. Dữ liệu lớn | 300.000 giờ, `k = 100.000` | 200.001 tổng, xong trong 2 giây |

## 2. Luồng chương trình

```
trips ← make_trips()
LẶP:
    in menu; choice ← nhập
    THỬ:
        "1": in từng giờ, rồi in số giờ
        "2": k ← hỏi và kiểm tra số giờ; (start, total) ← busiest(trips, k); in khung và tổng
        "3": như "2" nhưng gọi quietest
        "4": k ← hỏi và kiểm tra số giờ; in moving_average(trips, k), mỗi số 1 chữ số thập phân
        "5": in "Tạm biệt!", DỪNG
        khác: in "Lựa chọn không hợp lệ, ..."
    BẮT ValueError e: in "Lỗi: " + e, quay lại menu
```

Số giờ được kiểm tra trước khi gọi hàm nghiệp vụ, nên trong `main.py` `busiest` và `quietest` không bao giờ trả `None`.

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

- **B1.** Nếu `k < 1` hoặc `k > n`: trả list rỗng, kết thúc.
- **B2.** `total` ← tổng `k` giờ đầu tiên; `sums` ← `[total]`.
- **B3.** `new_hour` ← `k`.
- **B4.** Nếu `new_hour = n`: trả `sums`, kết thúc.
- **B5.** `total` ← `total + trips[new_hour] - trips[new_hour - k]`.
- **B6.** Thêm `total` vào cuối `sums`; tăng `new_hour` thêm 1; quay lại B4.

```mermaid
flowchart TD
    A([Bắt đầu: trips, k]) --> B{"1 ≤ k ≤ n?"}
    B -- Sai --> C[/"Trả list rỗng"/]
    B -- Đúng --> D["total ← tổng k giờ đầu<br/>sums ← [total]<br/>new_hour ← k"]
    D --> E{"new_hour < n?"}
    E -- Đúng --> F["total ← total + trips[new_hour] - trips[new_hour - k]"]
    F --> G["Thêm total vào sums<br/>new_hour ← new_hour + 1"]
    G --> E
    E -- Sai --> H[/"Trả sums"/]
    C --> Z([Kết thúc])
    H --> Z
```

**Chạy tay với `k = 3`** (số chuyến các giờ 0 đến 6: 40, 25, 15, 10, 20, 60, 180):

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| 0h-2h | 0h, 1h, 2h (khung đầu, cộng đủ) | Không | 40 + 25 + 15 = **80** |
| 1h-3h | 3h (10) | 0h (40) | 80 + 10 - 40 = **50** |
| 2h-4h | 4h (20) | 1h (25) | 50 + 20 - 25 = **45** |
| 3h-5h | 5h (60) | 2h (15) | 45 + 60 - 15 = **90** |
| 4h-6h | 6h (180) | 3h (10) | 90 + 180 - 10 = **260** |

Khung 2h-4h với 45 chuyến cũng là khung 3 giờ vắng nhất trong ngày.

## 4. Số khung; dấu so sánh trong busiest

**Số khung là `n - k + 1`.** Khung bắt đầu ở `s` kết thúc ở `s + k - 1`, giờ này không được vượt quá giờ cuối `n - 1`, nên `s` chạy từ 0 đến `n - k`.

| `n` | `k` | Số khung |
|---|---|---|
| 24 | 1 | 24 |
| 24 | 3 | 22 |
| 24 | 24 | 1 |
| 24 | 25 | Không có |

Khi `k > n` thì `n - k < 0`: ngay cả khung bắt đầu ở giờ 0 cũng cần giờ `k - 1`, là giờ không có trong dữ liệu. Vì vậy không có khung nào, hàm trả list rỗng.

**`busiest` dùng `>`.** Các khung được duyệt từ sớm đến muộn, chỉ thay kết quả khi khung mới **đông hơn hẳn**. Với `k = 1`:

| Lúc xét | Đang giữ | `>` | `>=` |
|---|---|---|---|
| Giờ 8 (510) | Giờ 7 (420) | 510 > 420: đổi sang giờ 8 | Đổi sang giờ 8 |
| Giờ 18 (510) | Giờ 8 (510) | 510 > 510 sai: **giữ giờ 8** | 510 >= 510 đúng: đổi sang giờ 18 (sai) |

Dùng `>=` chính là lỗi "báo khung muộn hơn" của bản cũ. Tương tự, `quietest` dùng `<`, không dùng `<=`.

## 5. Số phép cộng và Big-O

Với n = 300.000, k = 100.000, số khung là 300.000 - 100.000 + 1 = 200.001. Tính tổng bắt đầu từ 0 nên cộng `k` số là `k` phép cộng; phép trừ cũng tính là một phép cộng.

| | Bản cũ (cộng lại từng khung) | Bản mới (cửa sổ trượt) |
|---|---|---|
| Khung đầu | 100.000 | 100.000 |
| Mỗi khung sau | 100.000 | 2 (thêm một giờ, bỏ một giờ) |
| Tổng số phép | 200.001 × 100.000 = **20.000.100.000** | 100.000 + 200.000 × 2 = **500.000** |
| Công thức | `(n - k + 1) · k` | `k + 2(n - k)` |
| Thời gian | O(n · k), xấu nhất O(n²) khi `k` khoảng `n / 2` | O(n), với mọi `k` |

Bản mới làm ít hơn khoảng 40.000 lần. Bộ nhớ là O(n - k + 1) cho list tổng, cộng O(k) cho bản cắt `trips[:k]` của khung đầu, tức là O(n). `busiest`, `quietest` và `moving_average` duyệt list tổng thêm một lượt nên vẫn là O(n).
