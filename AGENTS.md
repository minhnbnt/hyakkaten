# hyakkaten - Project Plan

## Architecture

```
User -> caddy:80 -> gateway:8000 (Django Template + Auth)
                    |
                    +-> staff_service / customer_service / laptop_service / clothes_service / cart_service
                    |
                    +-> MariaDB (moi service co DB rieng)
```

## Containers

| Service | Containers | Port |
|---------|------------|------|
| caddy | caddy | 80, 443 |
| gateway | gateway-web | 8000 |
| mariadb | mariadb | 3306 |
| staff | staff-web | 8001 |
| customer | customer-web | 8002 |
| laptop | laptop-web | 8003 |
| clothes | clothes-web | 8005 |
| cart | cart-web | 8006 |

## Models

| Service | Model | Fields |
|---------|-------|--------|
| staff | Staff | id, name, email, phone, position, department, created_at, updated_at |
| customer | Customer | id, name, email, phone, address, created_at, updated_at |
| laptop | Laptop | id, name, brand, model, price, specs (JSON), stock, image_url, created_at, updated_at |
| clothes | Clothes | id, name, brand, size, color, price, material, stock, image_url, created_at, updated_at |
| cart | Cart | id, customer_id, created_at, updated_at |
| cart | CartItem | id, cart_id, product_type, product_id, quantity, created_at, updated_at |

## Authentication & Authorization

| Role | Permissions |
|------|-------------|
| Staff | CRUD: staff, laptop, clothes |
| Customer | READ: laptop, clothes / UPDATE: profile / Cart: add, clear |

## API Endpoints

| Service | Methods | Endpoints |
|---------|---------|-----------|
| staff | GET/POST/PUT/DELETE | `/api/staff/`, `/api/staff/<id>/` |
| customer | GET/POST/PUT/DELETE | `/api/customer/`, `/api/customer/<id>/` |
| laptop | GET/POST/PUT/DELETE | `/api/laptop/`, `/api/laptop/<id>/` |
| clothes | GET/POST/PUT/DELETE | `/api/clothes/`, `/api/clothes/<id>/` |
| cart | GET/POST/PUT/DELETE | `/api/cart/`, `/api/cart/<id>/` |
| cart | POST | `/api/cart/add/`, `/api/cart/clear/` |

## Templates

| UI | Routes | Description |
|----|--------|-------------|
| Login | `/login/`, `/logout/` | Login page |
| Staff UI | `/staff/` | Dashboard |
| Staff UI | `/staff/staff/` | CRUD Staff |
| Staff UI | `/staff/laptop/` | CRUD Laptop |
| Staff UI | `/staff/clothes/` | CRUD Clothes |
| Customer UI | `/customer/` | Dashboard + featured products |
| Customer UI | `/customer/products/` | View laptop + clothes |
| Customer UI | `/customer/cart/` | View/Edit cart |
| Customer UI | `/customer/profile/` | View/Edit profile |

## Seed Data

| Service | Data |
|---------|------|
| Staff | 5 nhan vien mau |
| Customer | 5 khach hang mau |
| Laptop | 8-12 laptop mau |
| Clothes | 8 clothes mau |

## File Structure (Target)

```
denshi_store/
|- MIGRATION_PLAN.md
|- AGENTS.md
|- compose.yml
|- Caddyfile
|- .env
|- .env.example
|
|- gateway/
|  |- Dockerfile
|  |- requirements.txt
|  |- manage.py
|  |- gateway/
|  |- apps/
|  `- templates/
|
|- mariadb/
|  `- docker-entrypoint-initdb.d/
|     `- 01-create-multiple-dbs.sql
|
`- services/
   |- staff/
   |- customer/
   |- laptop/
   |- clothes/
   `- cart/
```

## Implementation Notes

1. Da bo mobile service, thay bang clothes service va cart service.
2. Da chuyen DB backend tu PostgreSQL sang MariaDB cho cac service.
3. Gateway tiep tuc dung sqlite cho auth/session de deployment don gian.
4. Brand hien thi tren giao dien duoc doi thanh hyakkaten.
