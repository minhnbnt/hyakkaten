from django.core.management.base import BaseCommand

from customer.models import Customer


class Command(BaseCommand):
    help = "Seed customer sample data"

    def handle(self, *args, **options):
        sample_rows = [
            {"name": "Hoang Minh Quan", "email": "quan.customer@hyakkaten.vn", "phone": "0912000001", "address": "Ha Noi"},
            {"name": "Nguyen Thanh Ha", "email": "ha.customer@hyakkaten.vn", "phone": "0912000002", "address": "Da Nang"},
            {"name": "Tran Van Long", "email": "long.customer@hyakkaten.vn", "phone": "0912000003", "address": "Hai Phong"},
            {"name": "Pham Thu Trang", "email": "trang.customer@hyakkaten.vn", "phone": "0912000004", "address": "Can Tho"},
            {"name": "Le Anh Tuan", "email": "tuan.customer@hyakkaten.vn", "phone": "0912000005", "address": "TP HCM"},
        ]
        created = 0
        for row in sample_rows:
            _, is_created = Customer.objects.get_or_create(email=row["email"], defaults=row)
            if is_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded customer data. New rows: {created}"))
