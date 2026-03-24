# Customer Dashboard — Design Override

> **Override Rule:** Trang này override MASTER.md.

---

## Page Layout

- **Padding:** `px-4 sm:px-6`, `py-8`
- **Max width:** max-w-7xl

---

## Hero Section

- `.glass rounded-3xl`
- Greeting: "Chào [User Name]!"
- Subtext: "Chào mừng đến với Denshi Store"

---

## Quick Actions

### Grid

- `grid-cols-1 md:grid-cols-2`
- `gap-5`

### Action Cards

- `.glass-card rounded-2xl p-6`
- Icon + Heading + Description

**Actions:**
1. Xem sản phẩm — "Laptop & Điện thoại"
2. Hồ sơ cá nhân — "Cập nhật thông tin"

---

## Featured Products Section

- Heading: "Sản phẩm nổi bật"
- Grid: `grid-cols-2 md:grid-cols-4`
- Product cards with image + name + price

---

## Navigation Pills

```
[Trang chủ] [Sản phẩm] [Hồ sơ]
Active: badge-purple
Inactive: ghost with hover
```

---

## Responsive

- Mobile: single column, stacked
- Desktop: 2-column actions, 4-column products

(End of file)