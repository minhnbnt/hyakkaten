# Mobile List Page — Design Override

> **Override Rule:** Trang này override MASTER.md.

---

## Page Header

```
Heading: "Quản lý Điện thoại"
Breadcrumb: Dashboard / Mobile
```

---

## Action Bar

- **Add Button:** `.btn-primary` — "Thêm điện thoại"
- **Search:** Glass input với icon prefix
- **Filter:** Category chips (Brand: Apple, Samsung, Xiaomi...)

---

## Product Grid

### Grid Layout

- `grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4`
- `gap-5`

### Card Design — `.glass-card`

- **Image:** h-44 object-cover, rounded-t-2xl
- **Badge:** ID (badge-purple), Stock status
- **Content:** p-4
  - Brand (badge-cyan)
  - Name (font-heading, H3)
  - Model (text-muted)
  - Price: gradient-text, bold
- **Actions:** Edit/Delete buttons at bottom

### Stock Badge Rules

| Stock | Badge | Text |
|-------|-------|------|
| 0 | badge-red | "Hết hàng" |
| <=5 | badge-pink | "Sắp hết (N)" |
| >5 | badge-green | "Còn hàng" |

---

## Empty State

- Icon + "Chưa có sản phẩm nào"
- CTA: "Thêm điện thoại đầu tiên"

---

## Modal for Add/Edit

- `.glass` overlay
- Max-width: max-w-2xl
- Form fields:
  - Name (text)
  - Brand (select)
  - Model (text)
  - Price (number)
  - Stock (number)
  - Image URL (url)
  - Specs (JSON textarea)
- Submit: btn-primary
- Cancel: btn-ghost

---

## Responsive

- Mobile: 1 column
- Tablet: 2 columns
- Desktop: 4 columns

(End of file)