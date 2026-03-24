# Staff Dashboard — Design Override

> **Override Rule:** Trang này override MASTER.md.

---

## Page Layout

- **Padding:** `px-4 sm:px-6`, `py-8`
- **Max width:** max-w-7xl

---

## Header Section

```
Heading: "Dashboard Staff"
Subtext: "Quản lý cửa hàng Denshi Store"
Font: Roboto Slab H1, gradient-text
```

---

## Stats Cards

### Grid Layout

- `grid-cols-1 sm:grid-cols-2 lg:grid-cols-4`
- `gap-5`

### Card Design

- `.glass-card` với hover lift (-3px)
- Icon gradient tint background
- Stats: [Tổng NV | Tổng Laptop | Tổng Mobile | Tổng KH]

### Stats Card Template

```html
<div class="glass-card rounded-2xl p-5 flex items-center gap-4">
  <div class="w-12 h-12 rounded-xl bg-gradient-to-br from-violet-500/20 to-pink-500/20 flex items-center justify-center">
    <!-- Icon SVG -->
  </div>
  <div>
    <p class="text-sm text-muted">Label</p>
    <p class="text-2xl font-heading font-bold text-primary">Number</p>
  </div>
</div>
```

---

## Quick Actions

### Grid

- `grid-cols-1 md:grid-cols-3`
- `gap-5`

### Action Cards

- `.glass rounded-2xl p-6`
- Icon + Heading + Description + CTA button

**Actions:**
1. Quản lý Nhân viên — "Thêm, sửa, xóa nhân viên"
2. Quản lý Laptop — "CRUD sản phẩm laptop"
3. Quản lý Mobile — "CRUD sản phẩm điện thoại"

---

## Recent Activity Section

- Glass panel
- List of recent actions (last 5 items)

---

## Navigation Pills

```
[Dashboard] [Nhân viên] [Laptop] [Mobile]
Active: badge-purple
Inactive: ghost with hover
```

---

## Responsive

- Mobile: single column, stacked cards
- Tablet: 2-column stats
- Desktop: 4-column stats, 3-column actions

(End of file)