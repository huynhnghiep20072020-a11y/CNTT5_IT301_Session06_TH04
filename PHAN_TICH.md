# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Xem lộ trình) | Không có dữ liệu nhập | In một dòng dạng `1. <điểm 1> -> 2. <điểm 2> -> ...` | Lộ trình rỗng in `Lộ trình trống.` |
| 2 (Chèn điểm dừng) | Vị trí chèn (`str` đổi sang `int` từ `1` đến `n + 1`), tên điểm dừng (`str`, 1..40 ký tự sau `strip()`) | Dịch từ cuối về vị trí chèn, in `Đã chèn vào vị trí <pos> (dịch <k> điểm).` (chèn đầu dịch `n`, chèn cuối dịch `0`) | Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`. Vị trí ngoài `1..n+1`: `Lỗi: Vị trí phải từ 1 đến <n+1>`. Tên rỗng hoặc >40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự`. Lộ trình giữ nguyên khi lỗi |
| 3 (Xóa điểm dừng) | Vị trí xóa (`str` đổi sang `int` từ `1` đến `n`) | Dịch từ vị trí xóa lên cuối sang trái rồi `pop()`, in `Đã xóa <tên> (dịch <k> điểm).` (xóa cuối dịch `0`) | Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`. Vị trí ngoài `1..n` hoặc lộ trình rỗng (`n = 0`): `Lỗi: Vị trí phải từ 1 đến <n>` |
| 4 (Sắp lại lộ trình — 2 cách) | Chọn (`str`: `"1"` đảo ngược, `"2"` xoay từ điểm `k`); cách `2` nhập thêm `k` (`str` -> `int` `1..n`) | Cách `1`: `Đã đảo ngược (<số> lần đổi chỗ).` Cách `2`: xoay tại chỗ bằng 3 lần đảo, in `Đã xoay (<số> lần đổi chỗ).` (`k = 1` giữ nguyên, `k = n` đưa điểm cuối lên đầu; 200.000 điểm xong trong 2 giây) | `k` không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`. `k` ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>`. Menu phụ ngoài `1..2`: `Lựa chọn không hợp lệ.` |
| Menu chính, menu phụ | Lựa chọn menu chính (`str`: `"1"`..`"5"`), menu phụ (`str`) | Thực thi chức năng tương ứng; chọn `"5"` in `Chúc tài xế giao hàng thuận lợi!` và thoát | Menu chính ngoài `"1"`..`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Menu phụ sai: `Lựa chọn không hợp lệ.` Chương trình không dừng vì lỗi |

## 2. Luồng chương trình

```text
Khởi tạo route = make_route()

Lặp vô hạn:
    Hiển thị menu chính (1..5)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()

    Nếu choice == "1":
        Nếu route rỗng -> in "Lộ trình trống."
        Ngược lại -> in "1. <điểm 1> -> 2. <điểm 2> -> ..."

    Ngược lại nếu choice == "2":
        Đọc pos qua read_pos("Vị trí chèn: ") và name = input("Tên điểm dừng: ")
        Gọi moves = insert_stop(route, pos, name) (kiểm tra biên, tên, append(None), dịch từ cuối về pos - 1)
        Nếu lỗi -> in "Lỗi: <thông báo>"
        Ngược lại -> in "Đã chèn vào vị trí <pos> (dịch <moves> điểm)."

    Ngược lại nếu choice == "3":
        Đọc pos qua read_pos("Vị trí xóa: ")
        Gọi removed_name, moves = remove_stop(route, pos) (kiểm tra biên, dịch từ pos - 1 lên cuối, pop())
        Nếu lỗi -> in "Lỗi: <thông báo>"
        Ngược lại -> in "Đã xóa <removed_name> (dịch <moves> điểm)."

    Ngược lại nếu choice == "4":
        Hiển thị menu phụ (1: Đảo ngược lộ trình, 2: Bắt đầu từ điểm thứ k)
        Đọc sub_choice
        Nếu sub_choice == "1":
            swaps = reverse_route(route)
            In "Đã đảo ngược (<swaps> lần đổi chỗ)."
        Ngược lại nếu sub_choice == "2":
            Đọc k qua read_pos("Bắt đầu từ điểm thứ: ")
            Gọi swaps = rotate_route(route, k) (3 lần gọi reverse_range tại chỗ)
            Nếu lỗi -> in "Lỗi: <thông báo>"
            Ngược lại -> in "Đã xoay (<swaps> lần đổi chỗ)."
        Ngược lại:
            In "Lựa chọn không hợp lệ."

    Ngược lại nếu choice == "5":
        In "Chúc tài xế giao hàng thuận lợi!"
        Thoát vòng lặp

    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Số điểm phải dịch

Với lộ trình có `n` điểm dừng:

| Thao tác | Vị trí 1 | Giữa (vị trí `p`) | Cuối | Big-O |
|---|---|---|---|---|
| Chèn (`insert_stop`) | `n` | `n - p + 1` (khoảng `n / 2`) | `0` (vị trí `n + 1`) | Xấu nhất `O(n)`, tốt nhất `O(1)` (cuối) |
| Xóa (`remove_stop`) | `n - 1` | `n - p` (khoảng `n / 2`) | `0` (vị trí `n`) | Xấu nhất `O(n)`, tốt nhất `O(1)` (cuối) |

Khi chèn phải dịch **từ cuối về vị trí chèn** để không ghi đè mất các điểm phía sau; khi xóa phải dịch **từ vị trí xóa lên cuối** sang trái 1 ô rồi mới gọi `pop()` xóa ô dư ở cuối.

## 4. Xoay bằng ba lần đảo

Chạy tay `rotate_route(route, 3)` trên 5 điểm mẫu `["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` (`split = k - 1 = 2`, đoạn đầu là chỉ số `0..1`, đoạn sau là chỉ số `2..4`):

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu (`0..1`, `1` lần đổi chỗ) | `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` |
| Đảo đoạn sau (`2..4`, `1` lần đổi chỗ) | `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` |
| Đảo cả list (`0..4`, `2` lần đổi chỗ) | `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` |

**Vì sao ba lần đảo cho đúng kết quả:**
- Gọi đoạn đầu `d = k - 1` điểm là `A` và đoạn sau `n - d` điểm là `B`, ta muốn biến `A B` thành `B A`.
- Đảo riêng `A` và `B` thu được `A^R B^R`. Khi đảo ngược toàn bộ danh sách ở bước 3, vị trí hai đoạn đổi chỗ cho nhau đồng thời từng đoạn bị đảo lần thứ hai trở lại đúng thứ tự ban đầu: `(A^R B^R)^R = (B^R)^R (A^R)^R = B A`.

Số lần đổi chỗ, bộ nhớ phụ:
- **Số lần đổi chỗ theo `n`:** Tổng cộng `floor(d / 2) + floor((n - d) / 2) + floor(n / 2) <= n` lần đổi chỗ (với `k = 3, n = 5` là `1 + 1 + 2 = 4` lần; với `n = 200.000, k = 100.001` là `50.000 + 50.000 + 100.000 = 200.000` lần) -> độ phức tạp thời gian **`O(n)`**.
- **Bộ nhớ phụ so với cách cắt lát (`route[d:] + route[:d]`):**
  - Cách ba lần đảo thao tác trực tiếp trên `route` chỉ dùng vài biến chỉ số -> bộ nhớ phụ **`O(1)`**.
  - Cách cắt lát phải tạo thêm các list mới chứa tổng cộng `n` phần tử -> tốn bộ nhớ phụ **`O(n)`** (gấp đôi lượng RAM cho list khi `n` lớn).
