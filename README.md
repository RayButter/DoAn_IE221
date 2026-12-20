# IE221 · Bán hàng theo đợt

Bản đầu có đăng ký, đăng nhập và quản lý sản phẩm. Nhóm dùng chung 5 bảng User, Product, SaleEvent, SaleItem và Order. Ba bảng cuối đã có cấu trúc để ghép phần đợt bán và đơn hàng.

## Chạy thử

Dùng Python 3.12. Mở PowerShell tại thư mục chứa manage.py.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe scripts/setup_local.py
```

Tạo database PostgreSQL trống tên `ie221_nhom`. Sửa thông tin kết nối trong `.env`, chú ý cổng mặc định trong file là 55432. Nếu muốn chạy nhanh bằng SQLite thì đặt `DB_ENGINE=sqlite`.

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

Mở http://127.0.0.1:8000/api/products để xem danh sách. Lúc đầu danh sách trống. Tài khoản mẫu là admin_demo, khach_a và khach_b. Mật khẩu lấy từ .env lúc tạo tài khoản.

## API hiện có

| Phương thức | Đường dẫn | Người dùng | Chức năng |
| --- | --- | --- | --- |
| POST | /api/register | Mọi người | Đăng ký bằng username, full_name, password |
| POST | /api/login | Mọi người | Đăng nhập bằng username, password |
| GET | /api/products | Mọi người | Xem danh sách. Admin xem cả hàng ngừng bán |
| POST | /api/products | Admin | Thêm sản phẩm |
| PUT | /api/products/{id} | Admin | Sửa tên, giá hoặc trạng thái bán |
| DELETE | /api/products/{id} | Admin | Xóa sản phẩm chưa dùng trong đợt bán |

Sau khi đăng nhập, gửi `Authorization: Bearer <access_token>` cho các thao tác quản trị. Ví dụ dữ liệu thêm sản phẩm là `{"name":"Áo thun","price":150000}`. Khi sửa, gửi lại tên và giá, có thể thêm `"is_active": false` để ngừng bán.

Chạy kiểm thử bằng `.\.venv\Scripts\python.exe manage.py test shop`. Tài khoản PostgreSQL cần quyền tạo CSDL thử.

## Phân công

- Nguyên phụ trách cấu hình, CSDL, tài khoản, phân quyền, sản phẩm và slide.
- Khang viết API tạo và xem đợt bán, đặt hàng, xem đơn, xác nhận và hủy đơn. Khang xử lý giữ hàng tối đa 5 phút và kiểm tra khi hai khách đặt món cuối.
- X viết hai lớp giảm giá theo phần trăm và theo số tiền, kiểm thử giá và làm bộ Postman. X thống nhất với Khang cách tính đơn giá khi tạo đợt.

Nhóm dự kiến có 11 API sau khi ghép bài. Hai đường dẫn /api/sales và /api/orders chưa hoạt động trong bản này.
