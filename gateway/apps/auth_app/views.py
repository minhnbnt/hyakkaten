import json
from functools import wraps
from typing import Any

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from apps.api_client.client import ServiceClient

from .forms import LoginForm
from .models import UserProfile

client = ServiceClient()


def _ensure_default_users() -> None:
    if not User.objects.filter(username="staff").exists():
        staff_user = User.objects.create_user(username="staff", email="staff@denshi.vn", password="staff123")
        UserProfile.objects.create(user=staff_user, role=UserProfile.ROLE_STAFF)
    else:
        staff_user = User.objects.get(username="staff")
        if not staff_user.email:
            staff_user.email = "staff@denshi.vn"
            staff_user.save(update_fields=["email"])

    if not User.objects.filter(username="customer").exists():
        customer_user = User.objects.create_user(username="customer", email="customer@denshi.vn", password="customer123")
        UserProfile.objects.create(user=customer_user, role=UserProfile.ROLE_CUSTOMER)
    else:
        customer_user = User.objects.get(username="customer")
        if not customer_user.email:
            customer_user.email = "customer@denshi.vn"
            customer_user.save(update_fields=["email"])


def _user_role(user: User) -> str:
    try:
        return user.profile.role
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=user, role=UserProfile.ROLE_CUSTOMER)
        return profile.role


def staff_required(view_func):
    @wraps(view_func)
    @login_required
    def _wrapped(request: HttpRequest, *args, **kwargs):
        if _user_role(request.user) != UserProfile.ROLE_STAFF:
            messages.error(request, "Bạn không có quyền truy cập trang staff.")
            return redirect("customer_dashboard")
        return view_func(request, *args, **kwargs)

    return _wrapped


def customer_required(view_func):
    @wraps(view_func)
    @login_required
    def _wrapped(request: HttpRequest, *args, **kwargs):
        if _user_role(request.user) != UserProfile.ROLE_CUSTOMER:
            messages.error(request, "Bạn không có quyền truy cập trang customer.")
            return redirect("staff_dashboard")
        return view_func(request, *args, **kwargs)

    return _wrapped


def home(request: HttpRequest) -> HttpResponse:
    if not request.user.is_authenticated:
        return redirect("login")
    role = _user_role(request.user)
    return redirect("staff_dashboard" if role == UserProfile.ROLE_STAFF else "customer_dashboard")


def login_view(request: HttpRequest) -> HttpResponse:
    _ensure_default_users()
    if request.user.is_authenticated:
        return redirect("home")

    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        username = form.cleaned_data["username"]
        password = form.cleaned_data["password"]
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, "Đăng nhập thành công")
            return redirect("home")
        messages.error(request, "Sai tài khoản hoặc mật khẩu")
    return render(request, "login.html", {"form": form})


@login_required
def logout_view(request: HttpRequest) -> HttpResponse:
    logout(request)
    messages.success(request, "Bạn đã đăng xuất")
    return redirect("login")


@staff_required
def staff_dashboard(request: HttpRequest) -> HttpResponse:
    staff_rows = client.list_items(client.staff_base, "/api/staff/")
    laptop_rows = client.list_items(client.laptop_base, "/api/laptop/")
    mobile_rows = client.list_items(client.mobile_base, "/api/mobile/")
    customer_rows = client.list_items(client.customer_base, "/api/customer/")
    return render(
        request,
        "staff/dashboard.html",
        {
            "stats": {
                "staff": len(staff_rows),
                "laptop": len(laptop_rows),
                "mobile": len(mobile_rows),
                "customer": len(customer_rows),
            },
            "recent": (staff_rows + laptop_rows + mobile_rows)[-5:],
        },
    )


@staff_required
def staff_list(request: HttpRequest) -> HttpResponse:
    search = request.GET.get("search", "").strip()
    items = client.list_items(client.staff_base, "/api/staff/", search=search)
    return render(request, "staff/staff_list.html", {"items": items, "search": search})


def _collect_staff_payload(request: HttpRequest) -> dict[str, Any]:
    return {
        "name": request.POST.get("name", "").strip(),
        "email": request.POST.get("email", "").strip(),
        "phone": request.POST.get("phone", "").strip(),
        "position": request.POST.get("position", "").strip(),
        "department": request.POST.get("department", "").strip(),
    }


@staff_required
def staff_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        ok = client.create_item(client.staff_base, "/api/staff/", _collect_staff_payload(request))
        messages.success(request, "Đã thêm nhân viên") if ok else messages.error(request, "Không thể thêm nhân viên")
        return redirect("staff_list")
    return render(request, "staff/staff_form.html", {"title": "Thêm nhân viên", "item": {}})


@staff_required
def staff_edit(request: HttpRequest, item_id: int) -> HttpResponse:
    item = client.get_item(client.staff_base, "/api/staff/", item_id)
    if not item:
        messages.error(request, "Không tìm thấy nhân viên")
        return redirect("staff_list")
    if request.method == "POST":
        ok = client.update_item(client.staff_base, "/api/staff/", item_id, _collect_staff_payload(request))
        messages.success(request, "Đã cập nhật nhân viên") if ok else messages.error(request, "Không thể cập nhật nhân viên")
        return redirect("staff_list")
    return render(request, "staff/staff_form.html", {"title": "Sửa nhân viên", "item": item})


@staff_required
def staff_delete(request: HttpRequest, item_id: int) -> HttpResponse:
    ok = client.delete_item(client.staff_base, "/api/staff/", item_id)
    messages.success(request, "Đã xóa nhân viên") if ok else messages.error(request, "Không thể xóa nhân viên")
    return redirect("staff_list")


def _collect_product_payload(request: HttpRequest) -> dict[str, Any]:
    specs_raw = request.POST.get("specs", "{}").strip() or "{}"
    try:
        specs_data = json.loads(specs_raw)
        if not isinstance(specs_data, dict):
            specs_data = {}
    except json.JSONDecodeError:
        specs_data = {}
    stock_raw = request.POST.get("stock", "0").strip()
    try:
        stock = int(stock_raw or 0)
    except ValueError:
        stock = 0

    return {
        "name": request.POST.get("name", "").strip(),
        "brand": request.POST.get("brand", "").strip(),
        "model": request.POST.get("model", "").strip(),
        "price": request.POST.get("price", "0").strip() or "0",
        "stock": stock,
        "image_url": request.POST.get("image_url", "").strip(),
        "specs": specs_data,
    }


@staff_required
def laptop_list(request: HttpRequest) -> HttpResponse:
    search = request.GET.get("search", "").strip()
    items = client.list_items(client.laptop_base, "/api/laptop/", search=search)
    return render(request, "staff/laptop_list.html", {"items": items, "search": search, "kind": "laptop"})


@staff_required
def laptop_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        ok = client.create_item(client.laptop_base, "/api/laptop/", _collect_product_payload(request))
        messages.success(request, "Đã thêm laptop") if ok else messages.error(request, "Không thể thêm laptop")
        return redirect("laptop_list")
    return render(
        request,
        "staff/product_form.html",
        {"title": "Thêm laptop", "item": {}, "kind": "laptop", "specs_text": "{}"},
    )


@staff_required
def laptop_edit(request: HttpRequest, item_id: int) -> HttpResponse:
    item = client.get_item(client.laptop_base, "/api/laptop/", item_id)
    if not item:
        messages.error(request, "Không tìm thấy laptop")
        return redirect("laptop_list")
    if request.method == "POST":
        ok = client.update_item(client.laptop_base, "/api/laptop/", item_id, _collect_product_payload(request))
        messages.success(request, "Đã cập nhật laptop") if ok else messages.error(request, "Không thể cập nhật laptop")
        return redirect("laptop_list")
    return render(
        request,
        "staff/product_form.html",
        {
            "title": "Sửa laptop",
            "item": item,
            "kind": "laptop",
            "specs_text": json.dumps(item.get("specs", {}), ensure_ascii=False, indent=2),
        },
    )


@staff_required
def laptop_delete(request: HttpRequest, item_id: int) -> HttpResponse:
    ok = client.delete_item(client.laptop_base, "/api/laptop/", item_id)
    messages.success(request, "Đã xóa laptop") if ok else messages.error(request, "Không thể xóa laptop")
    return redirect("laptop_list")


@staff_required
def mobile_list(request: HttpRequest) -> HttpResponse:
    search = request.GET.get("search", "").strip()
    items = client.list_items(client.mobile_base, "/api/mobile/", search=search)
    return render(request, "staff/mobile_list.html", {"items": items, "search": search, "kind": "mobile"})


@staff_required
def mobile_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        ok = client.create_item(client.mobile_base, "/api/mobile/", _collect_product_payload(request))
        messages.success(request, "Đã thêm điện thoại") if ok else messages.error(request, "Không thể thêm điện thoại")
        return redirect("mobile_list")
    return render(
        request,
        "staff/product_form.html",
        {"title": "Thêm điện thoại", "item": {}, "kind": "mobile", "specs_text": "{}"},
    )


@staff_required
def mobile_edit(request: HttpRequest, item_id: int) -> HttpResponse:
    item = client.get_item(client.mobile_base, "/api/mobile/", item_id)
    if not item:
        messages.error(request, "Không tìm thấy điện thoại")
        return redirect("mobile_list")
    if request.method == "POST":
        ok = client.update_item(client.mobile_base, "/api/mobile/", item_id, _collect_product_payload(request))
        messages.success(request, "Đã cập nhật điện thoại") if ok else messages.error(request, "Không thể cập nhật điện thoại")
        return redirect("mobile_list")
    return render(
        request,
        "staff/product_form.html",
        {
            "title": "Sửa điện thoại",
            "item": item,
            "kind": "mobile",
            "specs_text": json.dumps(item.get("specs", {}), ensure_ascii=False, indent=2),
        },
    )


@staff_required
def mobile_delete(request: HttpRequest, item_id: int) -> HttpResponse:
    ok = client.delete_item(client.mobile_base, "/api/mobile/", item_id)
    messages.success(request, "Đã xóa điện thoại") if ok else messages.error(request, "Không thể xóa điện thoại")
    return redirect("mobile_list")


@customer_required
def customer_dashboard(request: HttpRequest) -> HttpResponse:
    laptop_rows = client.list_items(client.laptop_base, "/api/laptop/")
    mobile_rows = client.list_items(client.mobile_base, "/api/mobile/")
    featured = (laptop_rows + mobile_rows)[:8]
    return render(request, "customer/dashboard.html", {"featured": featured})


@customer_required
def product_list(request: HttpRequest) -> HttpResponse:
    search = request.GET.get("search", "").strip().lower()
    product_type = request.GET.get("type", "all")
    laptop_rows = client.list_items(client.laptop_base, "/api/laptop/") if product_type in ("all", "laptop") else []
    mobile_rows = client.list_items(client.mobile_base, "/api/mobile/") if product_type in ("all", "mobile") else []
    items = [{**row, "product_type": "laptop"} for row in laptop_rows] + [
        {**row, "product_type": "mobile"} for row in mobile_rows
    ]
    if search:
        items = [
            item
            for item in items
            if search in str(item.get("name", "")).lower()
            or search in str(item.get("brand", "")).lower()
            or search in str(item.get("model", "")).lower()
        ]
    return render(request, "customer/product_list.html", {"items": items, "search": search, "product_type": product_type})


def _normalize_specs(raw_specs: Any) -> dict[str, Any]:
    if isinstance(raw_specs, dict):
        return raw_specs
    if isinstance(raw_specs, str):
        try:
            parsed = json.loads(raw_specs)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            return {}
    return {}


@customer_required
def product_detail(request: HttpRequest, product_type: str, item_id: int) -> HttpResponse:
    normalized_type = (product_type or "").strip().lower()
    if normalized_type not in ("laptop", "mobile"):
        messages.error(request, "Loại sản phẩm không hợp lệ")
        return redirect("product_list")

    base = client.laptop_base if normalized_type == "laptop" else client.mobile_base
    endpoint = "/api/laptop/" if normalized_type == "laptop" else "/api/mobile/"
    item = client.get_item(base, endpoint, item_id)

    if not item:
        messages.error(request, "Không tìm thấy sản phẩm")
        return redirect("product_list")

    item["product_type"] = normalized_type
    item["specs"] = _normalize_specs(item.get("specs"))

    related_rows = client.list_items(base, endpoint, search=str(item.get("brand", "")))
    related = [row for row in related_rows if int(row.get("id", 0)) != item_id][:4]

    return render(request, "customer/product_detail.html", {"item": item, "related": related})


@customer_required
def customer_profile(request: HttpRequest) -> HttpResponse:
    lookup_email = (request.user.email or "").strip().lower()
    customer_rows = client.list_items(client.customer_base, "/api/customer/")
    item = next((row for row in customer_rows if str(row.get("email", "")).strip().lower() == lookup_email), None)

    if request.method == "POST":
        payload = {
            "name": request.POST.get("name", "").strip(),
            "email": (request.POST.get("email", "").strip() or request.user.email or "").strip(),
            "phone": request.POST.get("phone", "").strip(),
            "address": request.POST.get("address", "").strip(),
        }
        ok = False
        if item:
            ok = client.update_item(client.customer_base, "/api/customer/", int(item["id"]), payload)
        else:
            ok = client.create_item(client.customer_base, "/api/customer/", payload)
        messages.success(request, "Đã cập nhật hồ sơ") if ok else messages.error(request, "Không thể cập nhật hồ sơ")
        return redirect("customer_profile")

    initial = item or {
        "name": request.user.get_full_name() or request.user.username,
        "email": request.user.email or "",
        "phone": "",
        "address": "",
    }
    return render(request, "customer/profile.html", {"item": initial})
