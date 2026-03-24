# Login Page — Design Override

> **Override Rule:** Trang này override MASTER.md. Nếu rule nào không đề cập ở đây, dùng MASTER.md.

---

## Page Layout

- **Container:** Centered, max-w-md, `.glass rounded-3xl`
- **Padding:** `p-8` (32px)
- **Spacing:** `gap-6` between elements

---

## Hero Section

```
Heading: "Đăng nhập Denshi Store"
Subtext: "Quản lý cửa hàng điện tử của bạn"
Font: Roboto Slab, gradient-text
```

---

## Form Design

### Input Fields

- Icon prefix (Lucide SVG)
- Glassmorphic border (rgba 167,139,250,0.30)
- Background: rgba(255,255,255,0.70)
- Border-radius: rounded-xl (12px)
- Focus: border-color violet, box-shadow

### Password Toggle

- Eye SVG icon
- JS togglePassword()

### Submit Button

- `.btn-primary` full width
- Text: "Đăng nhập"

---

## Links

- "Quên mật khẩu?" — link text muted
- "Đăng ký" — link to register page

---

## Decorative Blobs

```html
<div class="absolute -top-20 -right-16 w-64 h-64 rounded-full pointer-events-none opacity-20"
     style="background: radial-gradient(circle, #A78BFA, transparent 70%);"></div>
<div class="absolute -bottom-16 -left-12 w-48 h-48 rounded-full pointer-events-none opacity-15"
     style="background: radial-gradient(circle, #F9A8D4, transparent 70%);"></div>
```

---

## Responsive

- Mobile: full width, p-6
- Tablet+: centered with glass container

(End of file)