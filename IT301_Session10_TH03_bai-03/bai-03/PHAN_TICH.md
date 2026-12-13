# Phân tích và Thiết kế — Sapo Print Template CLI (IT-301 Session 10 - TH03)

## 1. Phân tích Input / Output từng chức năng

### Chức năng 1: Xem các mẫu in (`handle_view`)
- **Input:** Không nhận nhập liệu từ bàn phím (đọc danh sách `templates: list[str]`).
- **Output (trường hợp thường):** In lần lượt từng mẫu kèm số thứ tự từ `1` (`1. Khách: {ten_khach} - Đơn [ma_don]`, ...).
- **Output (ngoại lệ):** Nếu danh sách trống, thông báo `"Danh sách mẫu in đang trống."`.

### Chức năng 2: Thêm mẫu in (`add_template` / `handle_add`)
- **Input:** Chuỗi `raw_text` nhập từ người dùng.
- **Output (trường hợp thường):** Chuỗi sau `clean()` hợp lệ $ightarrow$ thêm vào cuối `templates`, in `"Đã thêm mẫu in thành công"`.
- **Output (các bẫy dữ liệu):**
  - **Bẫy 1 (`([)]`):** Không thêm vào danh sách, in `"Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2"`.
  - **Bẫy 2 (`"{" "}"` vs `"chưa đóng`):** Nếu nháy kép đóng đủ, các ngoặc bên trong bị bỏ qua $ightarrow$ hợp lệ và thêm thành công. Nếu thiếu nháy kép đóng $ightarrow$ báo `"Vị trí <pos>: dấu nháy kép chưa được đóng"`.
  - **Bẫy 3 (`a)(`):** Gặp `)` ở vị trí 2 khi ngăn xếp rỗng $ightarrow$ báo ngay `"Vị trí 2: dấu ')' không có ngoặc mở tương ứng"`, dừng duyệt.
  - **Bẫy 4 (`{[( `):** Duyệt hết chuỗi, lấy đỉnh ngăn xếp $ightarrow$ báo `"Vị trí 3: dấu '(' chưa được đóng"`.
  - **Bẫy 5 (Chuỗi trống hoặc $> 200$ ký tự):** Báo `"Mẫu in không được để trống"` hoặc `"Mẫu in vượt quá 200 ký tự"`.

### Chức năng 3: Kiểm tra một mẫu (`check_template` / `handle_check`)
- **Input:** Chế độ kiểm tra (`1` hoặc `2`) và chuỗi `raw_text`.
- **Output:**
  - Chế độ `1`: In `"Hợp lệ"` hoặc `"Không hợp lệ"`.
  - Chế độ `2`: In `"Hợp lệ"` hoặc thông báo lỗi chi tiết đầu tiên kèm vị trí (tính từ 1 sau khi `strip()`).
  - **Bẫy 5 (Menu phụ nhập sai khác `1`, `2`):** In `"Lựa chọn không hợp lệ"` và quay về menu chính mà không dừng chương trình.

### Chức năng 4: Thoát & Nhập sai menu chính
- Nhập `4`: In `"Tạm biệt!"` và kết thúc vòng lặp.
- Nhập ngoài `1..4` (Bẫy 5): In `"Chức năng không hợp lệ, vui lòng chọn từ 1 đến 4."` và lặp lại menu.

---

## 2. Luồng chương trình (Mã giả)

```text
KHỞI TẠO templates = make_templates()
LẶP VÔ HẠN:
    HIỂN THỊ menu chính (1-4)
    ĐỌC choice
    NẾU choice == "1": in danh sách templates
    NGƯỢC LẠI NẾU choice == "2":
        ĐỌC raw_text
        ok, msg = check_template(clean(raw_text))
        NẾU ok: templates.append(clean(raw_text))
        IN msg
    NGƯỢC LẠI NẾU choice == "3":
        ĐỌC mode (1 hoặc 2)
        NẾU mode không thuộc {"1", "2"}: IN thông báo lỗi, TIẾP TỤC vòng lặp
        ĐỌC raw_text
        ok, msg = check_template(raw_text)
        IN kết quả theo mode
    NGƯỢC LẠI NẾU choice == "4": THOÁT
    NGƯỢC LẠI: IN thông báo chọn sai
```

---

## 3. Chạy tay `check_template`

### Trường hợp A: `"Giảm (10%]"` (độ dài 10)
Các ký tự từ 1 đến 5 (`G`, `i`, `ả`, `m`, ` `) không phải ngoặc nên bỏ qua.

| Bước | Vị trí (`idx`) | Ký tự (`ch`) | Thao tác trên `LinkedStack` | Nội dung ngăn xếp (Đỉnh $ightarrow$ Đáy) |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 6 | `(` | `push(('(', 6))` | `[ ('(', 6) ]` |
| 2 | 7..9 | `1`, `0`, `%` | Bỏ qua | `[ ('(', 6) ]` |
| 3 | 10 | `]` | `pop()` $ightarrow$ `('(', 6)`. Không khớp `']'` với `'('`! | `[]` (Dừng & báo lỗi vị trí 10) |

$ightarrow$ **Kết quả:** `(False, "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6")`.

### Trường hợp B: `"([)]"` (độ dài 4)

| Bước | Vị trí (`idx`) | Ký tự (`ch`) | Thao tác trên `LinkedStack` | Nội dung ngăn xếp (Đỉnh $ightarrow$ Đáy) |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1 | `(` | `push(('(', 1))` | `[ ('(', 1) ]` |
| 2 | 2 | `[` | `push(('[', 2))` | `[ ('[', 2), ('(', 1) ]` |
| 3 | 3 | `)` | `pop()` $ightarrow$ `('[', 2)`. Không khớp `')'` với `'['`! | `[ ('(', 1) ]` (Dừng & báo lỗi vị trí 3) |

$ightarrow$ **Kết quả:** `(False, "Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2")`.

---

## 4. Phân tích thuật toán & Độ phức tạp

1. **Vì sao chỉ đếm số ngoặc là không đủ?**
   - Phép đếm chỉ kiểm tra **tổng số lượng** ngoặc mở bằng ngoặc đóng, hoàn toàn làm mất thông tin về **thứ tự lồng nhau (LIFO)**. Ví dụ `([)]` có 1 `(`, 1 `)`, 1 `[`, 1 `]` nhưng cặp ngoặc trong `[` lại đóng sau khi cặp ngoặc ngoài `(` đã đóng, vi phạm cấu trúc phân cấp. Tương tự `)(` cũng có số lượng bằng nhau nhưng ngoặc đóng xuất hiện trước ngoặc mở.
2. **Độ phức tạp thời gian (Big-O):**
   - Với độ dài chuỗi mẫu sau `clean()` là $n$, vòng lặp duyệt qua từng ký tự đúng 1 lần; mỗi thao tác `push`, `pop`, `peek`, `is_empty` trên `LinkedStack` đều tốn $O(1)$. Do đó tổng thời gian chạy là **$O(n)$**.
3. **Bộ nhớ ngăn xếp nhiều nhất khi nào?**
   - Ngăn xếp đạt kích thước lớn nhất trong trường hợp xấu nhất khi toàn bộ $n$ ký tự của mẫu đều là **dấu ngoặc mở** nằm ngoài dấu nháy kép (ví dụ `"((((...((("` với $n = 200$). Khi đó không có phần tử nào được `pop()` trong quá trình duyệt và ngăn xếp chứa tối đa $n$ nút ($O(n)$ bộ nhớ).
