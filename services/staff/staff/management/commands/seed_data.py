from django.core.management.base import BaseCommand

from staff.models import Staff


class Command(BaseCommand):
    help = "Seed staff sample data"

    def handle(self, *args, **options):
        sample_rows = [
            {"name": "Nguyen Van An", "email": "an.staff@hyakkaten.vn", "phone": "0901000001", "position": "Manager", "department": "Operations"},
            {"name": "Tran Thi Bich", "email": "bich.staff@hyakkaten.vn", "phone": "0901000002", "position": "Sales Lead", "department": "Sales"},
            {"name": "Le Hoang Phuc", "email": "phuc.staff@hyakkaten.vn", "phone": "0901000003", "position": "Inventory", "department": "Warehouse"},
            {"name": "Pham Gia Huy", "email": "huy.staff@hyakkaten.vn", "phone": "0901000004", "position": "Support", "department": "Customer Care"},
            {"name": "Do Minh Chau", "email": "chau.staff@hyakkaten.vn", "phone": "0901000005", "position": "Cashier", "department": "Finance"},
        ]
        created = 0
        for row in sample_rows:
            _, is_created = Staff.objects.get_or_create(email=row["email"], defaults=row)
            if is_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded staff data. New rows: {created}"))
