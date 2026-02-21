# BUFF VOTE - Auto Voting Script

Script tự động vote cho bstage polling bằng cách tạo tài khoản tạm thời.

## 🚀 Tính năng

- ✅ Tự động tạo email tạm từ 10minutemail
- ✅ Tự động đăng ký tài khoản bstage
- ✅ Tự động xác thực email
- ✅ Tự động vote cho người được chọn
- ✅ Chạy đa luồng (10 task song song)
- ✅ Tự động lặp lại quy trình
- ✅ Không cần tương tác thủ công

## 📦 Yêu cầu

- Python 3.11 trở lên
- Windows OS
- Kết nối Internet ổn định
- Google Chrome (hoặc Chromium sẽ tự động cài đặt)

## 📖 Hướng dẫn sử dụng

### 🔥 Hướng dẫn chi tiết

Xem hướng dẫn đầy đủ cho người mới trong file [GUIDE.md](GUIDE.md)

### ⚡ Cài đặt nhanh (Cho người đã biết)

1. **Clone repository:**
   ```bash
   git clone https://github.com/yourusername/BUFF_VOTE.git
   cd BUFF_VOTE
   ```

2. **Cài đặt Python dependencies:**
   ```bash
   pip install playwright
   playwright install chromium
   ```

3. **Chạy script:**
   ```bash
   python buff.py
   ```

## ⚙️ Cấu hình

Mở file `buff.py` và chỉnh sửa các tham số:

```python
# Số vote mỗi task
VOTES_PER_TASK = 1000  # Thay đổi số lượng vote mỗi task

# Số task chạy song song
NUM_TASKS = 10  # Thay đổi số lượng task (khuyên dùng 5-10)
```

**Ví dụ:**
- 10 tasks × 1000 votes = 10,000 votes tổng cộng
- 5 tasks × 500 votes = 2,500 votes tổng cộng

## 📊 Hiệu suất

- Mỗi vote: ~30-60 giây
- 10 task song song: Nhanh hơn ~10 lần so với chạy đơn
- Ước tính: ~100-200 votes/giờ (tùy kết nối internet)

## 🛠️ Cấu trúc Project

```
BUFF_VOTE/
├── buff.py              # Script chính
├── GUIDE.md             # Hướng dẫn chi tiết cho người mới
├── README.md            # File này
└── requirements.txt     # Danh sách thư viện (tùy chọn)
```

## 📝 Workflow

```
1. Lấy email tạm từ 10minutemail.one
2. Vào bstageplus.com/my
3. Click "Log In"
4. Nhập email → Click "Tiếp tục"
5. Click "Đăng ký ngay"
6. Lấy mã xác thực từ email
7. Nhập mã → Click "Xác thực"
8. Đợi "Đã xác thực thành công"
9. Nhập password → Đồng ý điều khoản
10. Đăng ký tài khoản
11. Click "b+PICK"
12. Chọn poll
13. Vote và submit
14. Lặp lại từ bước 1
```

## 🔧 Xử lý lỗi

### Lỗi: `python is not recognized`
```bash
# Cài lại Python và tích "Add Python to PATH"
# Hoặc thêm Python vào PATH thủ công
```

### Lỗi: `No module named 'playwright'`
```bash
pip install playwright
playwright install chromium
```

### Lỗi: Timeout hoặc Element not found
- Kiểm tra kết nối internet
- Website có thể đã thay đổi cấu trúc
- Thử chạy lại script

## ⚠️ Lưu ý quan trọng

- Script sử dụng Chrome browser để tự động hóa
- Mỗi lần chạy sẽ tạo tài khoản mới với email tạm
- Không được sử dụng script để spam hoặc vi phạm điều khoản dịch vụ
- Sử dụng với trách nhiệm

## 🤝 Đóng góp

Nếu bạn muốn đóng góp:
1. Fork repository
2. Tạo branch mới (`git checkout -b feature/AmazingFeature`)
3. Commit thay đổi (`git commit -m 'Add some AmazingFeature'`)
4. Push lên branch (`git push origin feature/AmazingFeature`)
5. Tạo Pull Request

## 📜 License

MIT License - Xem file LICENSE để biết thêm chi tiết

## 💬 Liên hệ & Hỗ trợ

- Báo lỗi: Tạo [Issue](https://github.com/yourusername/BUFF_VOTE/issues)
- Đóng góp: Tạo [Pull Request](https://github.com/yourusername/BUFF_VOTE/pulls)

---

**⭐ Nếu thấy hữu ích, hãy cho project một star!**

**🎉 Chúc bạn thành công!**
