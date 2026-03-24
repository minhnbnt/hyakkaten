# Staff List Page — Design Override

> **Override Rule:** Trang này override MASTER.md.

---

## Page Header

```
Heading: "Quản lý Nhân viên"
Breadcrumb: Dashboard / Nhân viên
```

---

## Action Bar

- **Add Button:** `.btn-primary` — "Thêm nhân viên"
- **Search:** Glass input với icon prefix

---

## Table Design

### Container

- `.glass rounded-2xl overflow-hidden`

### Table Style

- Header: bg-gradient violet→pink, text white, font-heading
- Rows: alternating bg-white/50, hover bg-violet-500/5
- Border: 1px solid rgba(167,139,250,0.20)

### Columns

| Column | Width | Style |
|--------|-------|-------|
| ID | w-16 | badge-purple |
| Tên | flex-1 | font-heading bold |
| Email | - | text-muted |
| Phone | - | - |
| Position | badge |
| Department | badge-cyan |
| Actions | w-32 | Edit/Delete icons |

---

## Edit/Delete Actions

- Edit: SVG pencil icon, `.btn-ghost` small
- Delete: SVG trash icon, `.btn-ghost` small, confirm dialog

---

## Empty State

- Icon + "Chưa có nhân viên nào"
- CTA: "Thêm nhân viên đầu tiên"

---

## Modal for Add/Edit

- `.glass` overlay
- Max-width: max-w-lg
- Form fields: name, email, phone, position, department
- Submit: btn-primary
- Cancel: btn-ghost

---

## Responsive

- Mobile: card layout instead of table
- Horizontal scroll on table if needed

(End of file)