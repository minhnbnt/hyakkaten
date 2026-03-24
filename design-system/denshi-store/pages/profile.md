# Customer Profile — Design Override

> **Override Rule:** Trang này override MASTER.md.

---

## Page Header

```
Heading: "Hồ sơ cá nhân"
Breadcrumb: Trang chủ / Hồ sơ
```

---

## Profile Card

### Layout

- `max-w-2xl mx-auto`
- `.glass rounded-3xl p-8`

### Sections

#### Avatar Section

- Default avatar: SVG user icon with gradient
- Name: font-heading, H2
- Email: text-muted

#### Info Form

- Fields: Name, Email, Phone, Address
- Style: Glass input with icon prefix
- Labels: text-muted

#### Actions

- Save: `.btn-primary`
- Cancel: `.btn-ghost`

---

## Password Change Section

- Separate glass panel
- Current password, new password, confirm
- Toggle password visibility

---

## Responsive

- Mobile: full width, stacked
- Desktop: centered card

(End of file)