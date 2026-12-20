"""Tạo .env cho máy cá nhân. Giữ nguyên file nếu đã tồn tại."""
import secrets
from pathlib import Path

root = Path(__file__).resolve().parent.parent
target = root / ".env"
if target.exists():
    print("Đã có .env, giữ nguyên cấu hình.")
else:
    template = (root / ".env.example").read_text(encoding="utf-8")
    template = template.replace("replace-with-a-random-secret-at-least-32-characters", secrets.token_urlsafe(48))
    target.write_text(template, encoding="utf-8")
    print("Đã tạo .env. Kiểm tra cấu hình PostgreSQL trước khi chạy migrate.")
