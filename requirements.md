Dựa trên nội dung trên bảng, project này yêu cầu bạn làm các bước chính sau:

---

## 🧩 1. Tạo project mới

- Khởi tạo project (có thể là backend/service-based).
- Có thể làm theo nhóm (trên bảng có ghi “nhóm”).

---

## 🧩 2. Xây dựng các service

Bạn cần tạo các service chính:

- **staff**
- **customer**
- **laptop**, **mobile**

Các chức năng cơ bản cho mỗi service:

- Thêm (create)
- Cập nhật (update)
- Tìm (search)

---

## 🧩 3. Thiết kế giao diện

- Tạo **2 giao diện riêng**:
  - Giao diện cho **staff**
  - Giao diện cho **customer**

- Có thể là web UI đơn giản hiển thị dữ liệu

---

## 🧩 4. Kết nối các service

- Giao diện phải gọi được service tương ứng
- Có thể dùng API (REST)

---

## 🧩 5. Docker hóa project

- “Build docker” → đóng gói project bằng Docker
- Mỗi service có thể chạy trong container riêng

---

## 🧩 6. Copy & chạy project

- Copy source code về máy
- Chạy project bằng Docker hoặc local
- Kiểm tra:
  - Màn hình tạo project/service
  - Hiển thị dữ liệu staff & customer
  - Chọn và thao tác được (CRUD)

---

## ✅ Tóm lại

Bạn cần:

1. Tạo project
2. Tạo các service (staff, customer, …)
3. Viết API (thêm, sửa, tìm)
4. Làm UI cho staff & customer
5. Kết nối UI với backend
6. Dockerize và chạy thử
