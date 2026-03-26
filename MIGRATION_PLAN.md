# Denshi Store - Migration Plan

## Các thay đổi cần thực hiện

| Thay đổi | Mô tả |
|----------|-------|
| **Bỏ** | mobile service |
| **Thêm** | clothes service, cart service |
| **Chuyển** | PostgreSQL → MariaDB |

## 🔐 Roles & Features

| Role | Features |
|------|----------|
| **Staff** | Nhập hàng, Cập nhật hàng (laptop, clothes) |
| **Customer** | Tạo giỏ, Thêm sản phẩm (laptop, clothes) |

## 📦 Containers (Sau khi migrate)

| Service | Port |
|---------|------|
| gateway | 8000 |
| staff | 8001 |
| customer | 8002 |
| laptop | 8003 |
| clothes | 8005 |
| cart | 8006 |

## 📊 Models

| Service | Model | Fields |
|---------|-------|--------|
| clothes | Clothes | id, name, brand, size, color, price, material, stock, image_url |
| cart | Cart | id, customer_id |
| cart_item | CartItem | id, cart_id, product_type, product_id, quantity |

## 📝 API Endpoints

| Service | Endpoints |
|---------|-----------|
| clothes | `/api/clothes/`, `/api/clothes/<id>/` |
| cart | `/api/cart/`, `/api/cart/add/`, `/api/cart/clear/` |

## 🎨 Templates cần thêm

- `/staff/clothes/` - CRUD Clothes
- `/customer/cart/` - View/Edit cart
- `/customer/products/` - View laptop & clothes