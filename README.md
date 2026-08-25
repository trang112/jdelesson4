# XSMB — Thu thập kết quả xổ số Miền Bắc

Pipeline Python lấy kết quả xổ số Miền Bắc từ API `xosoapi.online`, lưu bản thô ra JSON, lọc và xuất CSV mở được bằng Excel.

## Luồng dữ liệu

```
API → api_connection.py → result2.json → transform.py → xsmb_results.csv
```

Bản thô được lưu trước khi xử lý, nên khi sửa logic lọc chỉ cần nạp lại JSON, không phải gọi API lần nữa.

## Cấu trúc

| File | Nhiệm vụ |
|---|---|
| `main.py` | CLI, điều phối toàn bộ |
| `xsmb/config.py` | API URL, key, cấu hình logging |
| `xsmb/api_connection.py` | Gọi API, phân trang, bỏ qua trang lỗi |
| `xsmb/storage.py` | Đọc/ghi JSON |
| `xsmb/transform.py` | Lọc vùng + 7 ngày gần nhất, xuất CSV |

