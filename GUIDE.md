# Hướng Dẫn Cài Đặt và Chạy Script Vote

## 📋 Mục Lục

## 2. Cài đặt Python

### Bước 1.1: Tải Python
1. Mở trình duyệt và truy cập: https://www.python.org/downloads/
2. Click vào nút **"Download Python 3.11.x"** (phiên bản mới nhất)
3. File cài đặt sẽ được tải về (khoảng 25-30 MB)

### Bước 1.2: Cài đặt Python
1. Mở file vừa tải về (có tên dạng `python-3.11.x-amd64.exe`)
2. **⚠️ QUAN TRỌNG:** Tích chọn ô **"Add Python to PATH"** ở dưới cùng
3. Click **"Install Now"**
4. Đợi quá trình cài đặt hoàn tất (2-3 phút)
5. Click **"Close"** khi hoàn thành

### Bước 1.3: Kiểm tra Python đã cài đặt thành công
1. Nhấn `Windows + R`
2. Gõ `cmd` và nhấn Enter
3. Trong cửa sổ màu đen, gõ:
   ```bash
   python --version
   ```
4. Nếu hiện ra `Python 3.11.x` là đã thành công ✅

---

## 2. Cài đặt các thư viện cần thiết

### Bước 2.1: Mở Terminal trong VSCode
1. Mở VSCode
2. Click **"Terminal"** → **"New Terminal"** (hoặc nhấn `` Ctrl + ` ``)
3. Terminal sẽ mở ở phía dưới cửa sổ VSCode
4. Đảm bảo đường dẫn hiện tại là thư mục BUFF_VOTE

### Bước 2.2: Cài đặt Playwright
1. Trong Terminal, gõ lệnh sau và nhấn Enter:
   ```bash
   pip install playwright
   ```
2. Đợi cài đặt hoàn tất (khoảng 1-2 phút)
3. Bạn sẽ thấy dòng `Successfully installed playwright...`

### Bước 2.3: Cài đặt trình duyệt cho Playwright
1. Gõ lệnh sau trong Terminal:
   ```bash
   playwright install chromium
   ```
2. Đợi tải và cài đặt trình duyệt (khoảng 2-3 phút, dung lượng ~100MB)
3. Khi hoàn tất, bạn sẽ thấy `✔ browser: chromium v...`

### Bước 2.4: Kiểm tra cài đặt
1. Gõ lệnh trong Terminal:
   ```bash
   pip list
   ```
2. Kéo lên tìm dòng có `playwright` trong danh sách
3. Nếu có hiện `playwright` với số version là đã cài đặt thành công ✅

---

## 3. Chạy script

### Bước 3.1: Cài đặt Visual Studio Code (VSCode)
1. Tải VSCode tại: https://code.visualstudio.com/
2. Click **"Download for Windows"**
3. Mở file cài đặt và làm theo hướng dẫn
4. Tích chọn tất cả các tùy chọn khi cài đặt (đặc biệt là "Add to PATH")

### Bước 3.2: Mở thư mục project trong VSCode
1. Mở VSCode
2. Click **"File"** → **"Open Folder"**
3. Chọn thư mục `C:\Users\huytehuy\Desktop\BUFF_VOTE`
4. Click **"Select Folder"**

### Bước 3.3: Cài đặt Python Extension (Chỉ làm 1 lần)
1. Click vào biểu tượng **Extensions** ở thanh bên trái (hoặc nhấn `Ctrl + Shift + X`)
2. Tìm kiếm **"Python"**
3. Click **"Install"** ở extension **"Python"** của Microsoft
4. Đợi cài đặt hoàn tất

### Bước 3.4: Chọn Python Interpreter
1. Nhấn `Ctrl + Shift + P` để mở Command Palette
2. Gõ **"Python: Select Interpreter"**
3. Chọn phiên bản Python 3.11.x vừa cài

### Bước 3.5: Chạy script
Có 2 cách để chạy:

**Cách 1: Dùng Terminal trong VSCode (Khuyên dùng)**
1. Click **"Terminal"** → **"New Terminal"** (hoặc nhấn `` Ctrl + ` ``)
2. Terminal sẽ mở ở phía dưới VSCode
3. Gõ lệnh:
   ```bash
   python buff.py
   ```
4. Nhấn Enter để chạy

**Cách 2: Dùng nút Run**
1. Mở file `buff.py` trong VSCode
2. Click vào nút **▶️ Run Python File** ở góc trên bên phải
3. Script sẽ chạy và kết quả hiện trong Terminal

### Bước 3.6: Theo dõi kết quả
- Kết quả sẽ hiển thị trong Terminal ở phía dưới VSCode
- Bạn sẽ thấy:
  - `Starting 10 parallel tasks...` - Bắt đầu 10 task
  - `[Task 1] --- Starting vote cycle 1/1000` - Mỗi task bắt đầu
  - `Getting temporary email...` - Đang lấy email
  - `Account created successfully!` - Tạo tài khoản thành công
  - `Vote submitted!` - Vote thành công ✅

---

## 4. Cấu hình script

### 4.1: Thay đổi số lượng vote
Mở file `buff.py` bằng Notepad, tìm đến dòng cuối cùng:

```python
# Number of votes per task
VOTES_PER_TASK = 1000  # ← Số vote mỗi task (thay đổi ở đây)
# Number of parallel tasks (default: 10)
NUM_TASKS = 10  # ← Số task chạy song song (thay đổi ở đây)
```

**Ví dụ:**
- Muốn chạy 5 task, mỗi task 500 vote → Tổng: 2,500 votes
  ```python
  VOTES_PER_TASK = 500
  NUM_TASKS = 5
  ```

### 4.2: Thay đổi mật khẩu
Tìm dòng có `@Khoi0909` trong file `buff.py` (có 2 chỗ):
```python
signup_page.fill("input[type='password']", "@Khoi0909")  # ← Thay đổi password ở đây
```

---

## 5. Xử lý lỗi thường gặp

### Lỗi: `python is not recognized`
**Nguyên nhân:** Python chưa được thêm vào PATH

**Cách khắc phục:**
1. Gỡ cài đặt Python
2. Cài lại và nhớ tích **"Add Python to PATH"** ✅

---

### Lỗi: `No module named 'playwright'`
**Nguyên nhân:** Chưa cài đặt thư viện Playwright

**Cách khắc phục:**
```bash
pip install playwright
playwright install chromium
```

---

### Lỗi: Script chạy nhưng không có gì xảy ra
**Nguyên nhân:** Chrome browser chưa được cài đặt

**Cách khắc phục:**
1. Cài đặt Google Chrome: https://www.google.com/chrome/
2. Hoặc chạy lại:
   ```bash
   playwright install chromium
   ```

---

### Lỗi: `Timeout` hoặc `Element not found`
**Nguyên nhân:** Kết nối internet chậm hoặc trang web thay đổi

**Cách khắc phục:**
1. Kiểm tra kết nối internet
2. Thử chạy lại script
3. Nếu vẫn lỗi, trang web có thể đã thay đổi cấu trúc

---

## 6. Theo dõi tiến độ

Khi script chạy, bạn sẽ thấy các thông báo:
- `[Task 1] --- Starting vote cycle 1/1000` - Bắt đầu vote
- `Getting temporary email...` - Đang lấy email
- `Account created successfully!` - Tạo tài khoản thành công
- `Vote submitted!` - Vote thành công ✅
- `[Task 1] Cycle 1 completed successfully!` - Hoàn thành 1 cycle

**Tổng quan tiến độ:**
- Script sẽ tự động tạo email tạm → Đăng ký tài khoản → Vote → Lặp lại
- 10 task chạy song song = nhanh hơn 10 lần
- Mỗi vote mất khoảng 30-60 giây

---

## 7. Dừng script

Để dừng script đang chạy trong VSCode:
1. Click vào Terminal (phía dưới VSCode)
2. Nhấn `Ctrl + C`
3. Script sẽ dừng lại ngay lập tức

**Hoặc:**
1. Click vào biểu tượng **🗑️ Kill Terminal** ở góc trên bên phải của Terminal
2. Terminal và script sẽ dừng hoàn toàn

---

## 8. Lưu ý quan trọng

⚠️ **Không đóng VSCode** khi script đang chạy
⚠️ **Không đóng Terminal** trong VSCode khi script đang chạy
⚠️ **Không tắt máy tính** khi script đang chạy
✅ Script sẽ tự động dừng khi hoàn thành số lượng vote đã cấu hình
✅ Bạn có thể mở nhiều Terminal trong VSCode để chạy nhiều script cùng lúc:
   - Click **"Terminal"** → **"New Terminal"** để mở thêm Terminal mới
   - Mỗi Terminal có thể chạy 1 script độc lập

---

## 9. Liên hệ hỗ trợ

Nếu gặp vấn đề không giải quyết được:
1. Chụp ảnh màn hình lỗi
2. Ghi lại những bước đã làm
3. Liên hệ để được hỗ trợ

---

---

# HƯỚNG DẪN CHO CHỦ PROJECT

## A. Hướng dẫn upload lên GitHub

### Bước A.1: Tạo tài khoản GitHub
1. Truy cập: https://github.com/
2. Click **"Sign up"**
3. Nhập email, tạo mật khẩu và username
4. Xác thực email
5. Hoàn thành đăng ký

### Bước A.2: Tạo Repository mới
1. Đăng nhập GitHub
2. Click nút **"+"** ở góc trên bên phải → **"New repository"**
3. Điền thông tin:
   - **Repository name:** `BUFF_VOTE` (hoặc tên bất kỳ)
   - **Description:** `Auto vote script for bstage polling` (tùy chọn)
   - **Public/Private:** Chọn **Public** để người khác tải được
   - ✅ Tích **"Add a README file"**
4. Click **"Create repository"**

### Bước A.3: Upload code lên GitHub

**Cách 1: Upload bằng Web (Dễ nhất - Khuyên dùng)**
1. Vào repository vừa tạo trên GitHub
2. Click **"Add file"** → **"Upload files"**
3. Kéo thả các file vào:
   - `buff.py`
   - `GUIDE.md`
   - `README.md` (nếu có)
4. Kéo xuống dưới, gõ commit message: `Initial commit`
5. Click **"Commit changes"**
6. Đợi upload hoàn tất ✅

**Cách 2: Upload bằng Git (Nâng cao)**
1. Cài đặt Git: https://git-scm.com/download/win
2. Mở Terminal trong VSCode (`` Ctrl + ` ``)
3. Di chuyển đến thư mục project:
   ```bash
   cd C:\Users\huytehuy\Desktop\BUFF_VOTE
   ```
4. Chạy các lệnh sau:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/username/BUFF_VOTE.git
   git push -u origin main
   ```
   (Thay `username` bằng username GitHub của bạn)

### Bước A.4: Tạo file README.md (Tùy chọn nhưng nên có)

Tạo file `README.md` trong thư mục project với nội dung:

```markdown
# BUFF VOTE - Auto Voting Script

Script tự động vote cho bstage polling bằng cách tạo tài khoản tạm thời.

## 🚀 Tính năng

- Tự động tạo email tạm từ 10minutemail
- Tự động đăng ký tài khoản bstage
- Tự động vote cho người được chọn
- Chạy đa luồng (10 task song song)
- Tự động lặp lại quy trình

## 📦 Yêu cầu

- Python 3.11+
- Windows OS
- Kết nối Internet

## 📖 Hướng dẫn sử dụng

Xem chi tiết trong file [GUIDE.md](GUIDE.md)

### Cài đặt nhanh

1. Tải project về máy
2. Cài đặt Python 3.11+
3. Cài đặt thư viện:
   ```bash
   pip install playwright
   playwright install chromium
   ```
4. Chạy script:
   ```bash
   python buff.py
   ```

## ⚙️ Cấu hình

Mở file `buff.py` và chỉnh sửa:
- `VOTES_PER_TASK`: Số vote mỗi task
- `NUM_TASKS`: Số task chạy song song

## 📝 License

MIT License

## 🙏 Lưu ý

Sử dụng script có trách nhiệm và tuân thủ điều khoản dịch vụ của website.
```

### Bước A.5: Chia sẻ link với người khác

1. Vào repository trên GitHub
2. Copy link từ thanh địa chỉ trình duyệt
   - Ví dụ: `https://github.com/yourusername/BUFF_VOTE`
3. Chia sẻ link này với người cần sử dụng
4. Người nhận sẽ làm theo phần **"HƯỚNG DẪN CHO NGƯỜI SỬ DỤNG"** phía trên

### Bước A.6: Cập nhật code (Khi có thay đổi)

**Cách 1: Upload lại file qua Web**
1. Vào repository trên GitHub
2. Click vào file cần sửa (ví dụ: `buff.py`)
3. Click biểu tượng **✏️ Edit** (bút chì)
4. Chỉnh sửa code
5. Kéo xuống dưới, gõ commit message mô tả thay đổi
6. Click **"Commit changes"**

**Cách 2: Push bằng Git**
```bash
git add .
git commit -m "Update code"
git push
```

---

## B. Tạo file .gitignore (Khuyên dùng)

Tạo file `.gitignore` trong thư mục project để loại bỏ các file không cần thiết:

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
*.egg-info/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Playwright
playwright/.local-browsers/
```

Upload file `.gitignore` lên GitHub cùng với code.

---

## C. Tips cho GitHub

### Viết commit message tốt
- ✅ `Add automatic voting feature`
- ✅ `Fix timeout issue in email verification`
- ✅ `Update to 10 parallel tasks`
- ❌ `update`
- ❌ `fix bug`

### Tổ chức file trong repository
```
BUFF_VOTE/
├── buff.py           # File chính
├── GUIDE.md          # Hướng dẫn chi tiết
├── README.md         # Giới thiệu ngắn gọn
├── .gitignore        # File loại trừ
└── requirements.txt  # Danh sách thư viện (tùy chọn)
```

### Tạo file requirements.txt (Tùy chọn)
Tạo file `requirements.txt` với nội dung:
```
playwright==1.40.0
```

Người dùng có thể cài đặt nhanh bằng:
```bash
pip install -r requirements.txt
```

---

**Chúc bạn thành công! 🎉**
