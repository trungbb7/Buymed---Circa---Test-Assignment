# Bài thực hành trực tuyến — A03

Tài liệu hướng dẫn chạy và kết quả của 3 bài trong đề `A03`.

## Cấu trúc thư mục

```text
Buymed_Test/
├── A03/                  # Đề bài, dữ liệu gốc và file mẫu
│   ├── DE_BAI.md
│   ├── orders.csv
│   ├── report.txt
│   ├── sample_v1.json
│   ├── sample_v2.json
│   └── starter.py
├── output/               # Kết quả đầu ra của Bài 1
│   ├── clean.csv
│   ├── excluded.csv
│   ├── summary.json
│   └── report2.txt
├── v1/                   # Bài 2: mã nguồn và bộ kiểm thử v1
│   ├── v1.py
│   ├── test_v1.py
│   ├── test_cases_v1.json
│   └── expected_output_v1.json
├── v2/                   # Bài 3: mã nguồn và bộ kiểm thử v2
│   ├── v2.py
│   ├── test_v2.py
│   ├── test_cases_v2.json
│   └── expected_output_v2.json
├── exam1.py              # Script xử lý dữ liệu Bài 1
└── README.md
```

## Môi trường chạy

- Python `3.13.5` (hoặc Python 3.10+)
- Các thư viện sử dụng: `pandas`, `numpy` (cho `exam1.py`) và `pytest` (cho kiểm thử tự động `v1`, `v2`).
- Cài đặt thư viện:

```powershell
pip install -r requirements.txt
```

---

## Bài 1 — Kiểm tra và sửa báo cáo doanh thu

### Cách chạy

Chạy từ thư mục gốc của project:

```powershell
python exam1.py
```

Script đọc `A03/orders.csv` và xuất ra:

- `output/clean.csv`
- `output/excluded.csv`
- `output/summary.json`

### Kết quả thực tế

- **Số đơn hợp lệ (`valid_orders`):** `20`
- **Số đơn bị loại:** `30`
- **Tổng doanh thu (`revenue_vnd`):** `10,018,900 VND`
- **Khách hàng có doanh thu cao nhất:** `C02` với `2,480,000 VND`

Doanh thu theo từng khách hàng (`summary.json`):

- `C01`: `1,910,000 VND`
- `C02`: `2,480,000 VND`
- `C03`: `1,390,000 VND`
- `C04`: `920,000 VND`
- `C05`: `1,170,000 VND`
- `C06`: `620,000 VND`
- `C07`: `1,528,900 VND`

### Giải thích sai sót và phân tích kinh doanh

1. **Sai sót trong báo cáo nháp (`A03/report.txt`):**
   - Báo cáo nháp ghi `50` dòng với doanh thu `23,300,146 VND` do cộng trực tiếp toàn bộ cột `amount` mà không làm sạch dữ liệu:
     - Không loại các đơn trùng `order_id`.
     - Không lọc trạng thái khác `COMPLETED` (`PENDING`, `CANCELLED`, `REFUNDED`).
     - Không loại đơn thiếu số tiền (`MISSING_AMOUNT`), đơn có số tiền âm (`-100`), và đơn có tiền tệ không hỗ trợ (`200 EUR`).
     - Không quy đổi `USD` sang `VND` theo tỷ giá `1 USD = 24,300 VND` (đơn `O006` là `23 USD` = `558,900 VND`).
2. **Có thể xác định lợi nhuận và cấp toàn bộ ngân sách ưu đãi cho `C02` hay không?**
   - **Không.** Doanh thu cao không đồng nghĩa với lợi nhuận cao (ví dụ đơn hàng giá trị lớn nhưng biên lợi nhuận thấp, chi phí vận hành/giao hàng cao, hoặc khách hàng có tỷ lệ hủy/hoàn đơn cao).
   - Việc dồn toàn bộ ngân sách ưu đãi cho một khách hàng duy nhất chỉ dựa trên doanh thu tiềm ẩn rủi ro lỗ nếu biên lợi nhuận ròng không đủ bù chi phí ưu đãi.
3. **Dữ liệu cần bổ sung để ra quyết định:**
   - Giá vốn hàng bán (COGS) / biên lợi nhuận gộp theo từng đơn hoặc từng sản phẩm.
   - Chi phí vận hành, chi phí giao hàng thực tế, chi phí xử lý hoàn/hủy đơn và chi phí khuyến mãi đã cấp trước đó.
   - Lịch sử hành vi khách hàng: tỷ lệ hoàn/hủy đơn, tần suất mua lại, giá trị vòng đời khách hàng (LTV).

### Cách đối chiếu kết quả Bài 1

- **Đối chiếu số dòng:** `20` dòng trong `output/clean.csv` + `30` dòng trong `output/excluded.csv` = `50` dòng dữ liệu trong `A03/orders.csv` (header là dòng 1, dữ liệu từ dòng 2 đến 51).
- **Đối chiếu tổng doanh thu:** Tổng cột `revenue_vnd` trong `output/clean.csv` = tổng các giá trị trong `revenue_by_customer` (`1,910,000 + 2,480,000 + 1,390,000 + 920,000 + 1,170,000 + 620,000 + 1,528,900 = 10,018,900`) = `revenue_vnd` trong `output/summary.json`.

---

## Bài 2 (`v1`)

### Cách chạy

```powershell
python .\v1\v1.py .\v1\test_cases_v1.json
```

### Kết quả chạy thực tế với `A03/sample_v1.json`

```json
[
  {
    "id": "S1",
    "automatic_discount": 0,
    "voucher_discount": 0,
    "shipping": 30000,
    "total": 30000
  },
  {
    "id": "S2",
    "automatic_discount": 0,
    "voucher_discount": 0,
    "shipping": 30000,
    "total": 30001
  },
  {
    "id": "S3",
    "automatic_discount": 0,
    "voucher_discount": 0,
    "shipping": 30000,
    "total": 489999
  }
]
```

### Kiểm thử tự động (`v1`)

```powershell
pytest v1
```

Kết quả thực tế: **`19 passed`** (bao gồm các mốc biên `460,000`, `460,001`, làm tròn xuống, trần `80,000`, miễn phí giao hàng tại `990,000`, bỏ qua trường dư, và các trường hợp `INVALID_INPUT` như số âm, vượt `1,000,000,000`, `float`, `bool`, `string`, `null`, thiếu trường).

---

## Bài 3 (`v2`) — Bổ sung trường `eligible`

### Phần đã thay đổi so với `v1`

- **Đầu vào:** Bổ sung trường bắt buộc `eligible` (số nguyên từ `0` đến `subtotal`). Nếu thiếu, sai kiểu dữ liệu hoặc `eligible > subtotal`, trả về `{"id": ..., "error": "INVALID_INPUT"}`.
- **Logic giảm giá tự động (`automatic_discount`):** Điều kiện ngưỡng `> 460,000` và mức giảm `11%` (làm tròn xuống, tối đa `80,000 VND`) được tính trên `eligible` thay cho `subtotal`.
- **Miễn phí giao hàng và tổng thanh toán:** Điều kiện miễn phí giao hàng (`subtotal >= 990,000`) và công thức `total = subtotal - automatic_discount - voucher_discount + shipping` vẫn dựa trên `subtotal` đầy đủ.

### Cách chạy

```powershell
python .\v2\v2.py .\v2\test_cases_v2.json
```

### Kết quả chạy thực tế với `A03/sample_v2.json`

```json
[
  {
    "id": "S1",
    "automatic_discount": 0,
    "voucher_discount": 0,
    "shipping": 30000,
    "total": 30000
  },
  {
    "id": "S2",
    "automatic_discount": 0,
    "voucher_discount": 0,
    "shipping": 30000,
    "total": 30001
  },
  {
    "id": "S3",
    "automatic_discount": 0,
    "voucher_discount": 0,
    "shipping": 30000,
    "total": 489999
  }
]
```

### Kiểm thử tự động (`v1` và `v2`)

```powershell
pytest v1 v2
```

Kết quả thực tế: **`43 passed in 3.05s`** (`19 passed` cho `v1` + `24 passed` cho `v2`, trong đó `v2` có 10 test hồi quy khi `eligible == subtotal`, 6 test trường hợp `eligible < subtotal`, và 8 test dữ liệu không hợp lệ cho `eligible`).

---

## Giả định và giới hạn

- **Bài 1:** Giả định các cột trong `orders.csv` đúng định dạng CSV chuẩn và cột `amount` khi có giá trị đều là số nguyên (với dữ liệu lớn hơn có thể có số thập phân ở chuỗi, nên kiểm tra chuỗi số nguyên trước khi ép kiểu).
- **Bài 2 & 3:** Giả định đầu vào JSON luôn là một mảng các object hợp lệ về mặt cú pháp JSON và mỗi phần tử đều có trường `id` duy nhất.

## Cách sử dụng AI và kiểm tra kết quả

- **Sử dụng AI:** Dùng AI để hỗ trợ review code sau khi thực hiện và giúp tạo các test cases, qua đó xử lý được một số lỗi logic và có bộ test cases bao phủ các trường hợp của đề bài.
- **Cách kiểm tra kết quả:**
  - Chạy trực tiếp `exam1.py` và đối chiếu thủ công tổng số dòng (`20 + 30 = 50`), số dòng trong `excluded.csv` với `A03/orders.csv`, và tổng doanh thu từng khách hàng.
  - Chạy `pytest v1 v2` và chạy CLI thực tế trên `A03/sample_v1.json`, `A03/sample_v2.json` để xác nhận toàn bộ test đều đạt.
