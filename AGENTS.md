# Denshi Store - Project Plan

## 🏗️ Architecture

```
User → nginx:80 → gateway:8000 (Django Template + Auth)
                    ↓
         staff_service / customer_service / laptop_service / mobile_service
                    ↓
              PostgreSQL (mỗi service có DB riêng)
```

## 📦 Containers (10)

| Service | Containers | Port |
|---------|------------|------|
| **caddy** | caddy | 80, 443 |
| **gateway** | gateway-web | 8000 |
| **staff** | staff-web + staff-db | 8001 |
| **customer** | customer-web + customer-db | 8002 |
| **laptop** | laptop-web + laptop-db | 8003 |
| **mobile** | mobile-web + mobile-db | 8004 |

## 📊 Models

| Service | Model | Fields |
|---------|-------|--------|
| **staff** | Staff | id, name, email, phone, position, department, created_at, updated_at |
| **customer** | Customer | id, name, email, phone, address, created_at, updated_at |
| **laptop** | Laptop | id, name, brand, model, price, specs (JSON), stock, image_url, created_at, updated_at |
| **mobile** | Mobile | id, name, brand, model, price, specs (JSON), stock, image_url, created_at, updated_at |

## 🔐 Authentication & Authorization

| Role | Permissions |
|------|-------------|
| **Staff** | CRUD: staff, laptop, mobile |
| **Customer** | READ: laptop, mobile / UPDATE: profile |

## 📝 API Endpoints

| Service | Methods | Endpoints |
|---------|---------|-----------|
| staff | GET/POST/PUT/DELETE | `/api/staff/`, `/api/staff/<id>/` |
| customer | GET/POST/PUT/DELETE | `/api/customer/`, `/api/customer/<id>/` |
| laptop | GET/POST/PUT/DELETE | `/api/laptop/`, `/api/laptop/<id>/` |
| mobile | GET/POST/PUT/DELETE | `/api/mobile/`, `/api/mobile/<id>/` |

## 🎨 Templates

| UI | Routes | Mô tả |
|----|--------|-------|
| **Login** | `/login/`, `/logout/` | Login page |
| **Staff UI** | `/staff/` | Dashboard |
| | `/staff/staff/` | CRUD Staff |
| | `/staff/laptop/` | CRUD Laptop |
| | `/staff/mobile/` | CRUD Mobile |
| **Customer UI** | `/customer/` | Dashboard + View products |
| | `/customer/profile/` | View/Edit profile |

## 🌱 Seed Data

| Service | Data |
|---------|------|
| **Staff** | 5 nhân viên mẫu |
| **Customer** | 5 khách hàng mẫu |
| **Laptop** | 8-10 laptop mẫu (Dell, MacBook, HP, Lenovo...) với hình ảnh |
| **Mobile** | 8-10 điện thoại mẫu (iPhone, Samsung, Xiaomi...) với hình ảnh |

## 📁 File Structure

```
denshi_store/
├── PLAN.md
├── docker-compose.yml
├── Caddyfile
│
├── gateway/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── manage.py
│   ├── gateway/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── staff/
│   │   │   ├── dashboard.html
│   │   │   ├── staff_list.html
│   │   │   ├── laptop_form.html
│   │   │   ├── laptop_list.html
│   │   │   ├── mobile_form.html
│   │   │   └── mobile_list.html
│   │   └── customer/
│   │       ├── dashboard.html
│   │       ├── product_list.html
│   │       └── profile.html
│   └── apps/
│       ├── __init__.py
│       ├── auth/
│       │   ├── __init__.py
│       │   ├── models.py
│       │   ├── views.py
│       │   ├── urls.py
│       │   └── forms.py
│       └── api_client/
│           ├── __init__.py
│           └── client.py
│
└── services/
    ├── staff/
    │   ├── Dockerfile
    │   ├── requirements.txt
    │   ├── manage.py
    │   ├── staff_service/
    │   │   ├── __init__.py
    │   │   ├── settings.py
    │   │   ├── urls.py
    │   │   └── wsgi.py
    │   └── staff/
    │       ├── __init__.py
    │       ├── models.py
    │       ├── serializers.py
    │       ├── views.py
    │       ├── urls.py
    │       └── management/
    │           └── commands/
    │               └── seed_data.py
    │
    ├── customer/
    │   ├── Dockerfile
    │   ├── requirements.txt
    │   ├── manage.py
    │   ├── customer_service/
    │   │   ├── __init__.py
    │   │   ├── settings.py
    │   │   ├── urls.py
    │   │   └── wsgi.py
    │   └── customer/
    │       ├── __init__.py
    │       ├── models.py
    │       ├── serializers.py
    │       ├── views.py
    │       ├── urls.py
    │       └── management/
    │           └── commands/
    │               └── seed_data.py
    │
    ├── laptop/
    │   ├── Dockerfile
    │   ├── requirements.txt
    │   ├── manage.py
    │   ├── laptop_service/
    │   │   ├── __init__.py
    │   │   ├── settings.py
    │   │   ├── urls.py
    │   │   └── wsgi.py
    │   └── laptop/
    │       ├── __init__.py
    │       ├── models.py
    │       ├── serializers.py
    │       ├── views.py
    │       ├── urls.py
    │       └── management/
    │           └── commands/
    │               └── seed_data.py
    │
    └── mobile/
        ├── Dockerfile
        ├── requirements.txt
        ├── manage.py
        ├── mobile_service/
        │   ├── __init__.py
        │   ├── settings.py
        │   ├── urls.py
        │   └── wsgi.py
        └── mobile/
            ├── __init__.py
            ├── models.py
            ├── serializers.py
            ├── views.py
            ├── urls.py
            └── management/
                └── commands/
                    └── seed_data.py
```

## 🎨 Design System

Design system sử dụng style **Violet-Pink-Cyan Glassmorphism**.

### Files

| File | Mô tả |
|------|-------|
| `design-system/denshi-store/MASTER.md` | Global design rules - Source of Truth |
| `design-system/denshi-store/pages/login.md` | Login page override |
| `design-system/denshi-store/pages/staff_dashboard.md` | Staff dashboard override |
| `design-system/denshi-store/pages/staff_list.md` | Staff list page override |
| `design-system/denshi-store/pages/laptop_list.md` | Laptop CRUD page override |
| `design-system/denshi-store/pages/mobile_list.md` | Mobile CRUD page override |
| `design-system/denshi-store/pages/customer_dashboard.md` | Customer dashboard override |
| `design-system/denshi-store/pages/product_list.md` | Customer product list override |
| `design-system/denshi-store/pages/profile.md` | Customer profile page override |

### Key Design Rules

- **Colors:** Primary `#7C3AED` (Violet), Secondary `#EC4899` (Pink), CTA `#06B6D4` (Cyan)
- **Background:** `#FAF5FF` (Light purple)
- **Typography:** Roboto Slab (heading), Roboto (body)
- **Style:** Glassmorphism + Vibrant & Block-based
- **Framework:** Tailwind CSS v4 (Browser CDN)

> **Note:** Khi implement template, check `design-system/denshi-store/pages/[page].md` trước. Nếu page có override, dùng rules trong đó. Nếu không, dùng MASTER.md.

---

## ⚙️ Implementation Steps

### Phase 1: Docker Infrastructure
1. Tạo docker-compose.yml với tất cả services
2. Tạo Caddyfile reverse proxy

### Phase 2: Backend Services
3. Tạo Django project cho staff service
4. Định nghĩa Staff model
5. Tạo API (serializers, views, urls)
6. Tạo seed data command
7. Tạo Dockerfile

8. Tạo Django project cho customer service
9. Định nghĩa Customer model
10. Tạo API
11. Tạo seed data command
12. Tạo Dockerfile

13. Tạo Django project cho laptop service
14. Định nghĩa Laptop model
15. Tạo API
16. Tạo seed data command
17. Tạo Dockerfile

18. Tạo Django project cho mobile service
19. Định nghĩa Mobile model
20. Tạo API
21. Tạo seed data command
22. Tạo Dockerfile

### Phase 3: Gateway + Frontend
23. Tạo Django project cho gateway
24. Cấu hình database cho auth session
25. Tạo auth app (models, views, forms, urls)
26. Tạo API client module
27. Tạo templates (staff UI, customer UI)
28. Tạo Dockerfile

### Phase 4: Testing
29. Build docker-compose
30. Run migrations và seed data
31. Test authentication
32. Test CRUD operations
33. Verify permissions