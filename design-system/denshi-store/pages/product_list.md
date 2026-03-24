# Customer Product List — Design Override

> **Override Rule:** Trang này override MASTER.md.

---

## Page Header

```
Heading: "Sản phẩm"
Subtext: "Khám phá laptop và điện thoại"
```

---

## Filter Tabs

- Tabs: [Tất cả] [Laptop] [Điện thoại]
- Active: `.btn-primary` style
- Inactive: ghost, hover effect

---

## Category Filter

- Chips: [Tất cả] [Dell] [Apple] [HP] [Lenovo] (for Laptop)
- Chips: [Tất cả] [iPhone] [Samsung] [Xiaomi] (for Mobile)

---

## Product Grid

### Grid Layout

- `grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4`
- `gap-5`

### Card Design — `.glass-card`

- **Image:** h-48 object-cover, rounded-t-2xl
- **Content:** p-4
  - Brand badge
  - Name (font-heading)
  - Model (text-muted)
  - Price: gradient-text, bold
- **CTA:** `.btn-cta` — "Xem chi tiết" (link to detail)

---

## Search

- Glass input with icon
- Search across products

---

## Empty State

- "Không tìm thấy sản phẩm nào"
- CTA: "Xóa bộ lọc"

---

## Responsive

- Mobile: 1-2 columns
- Desktop: 4 columns

(End of file)