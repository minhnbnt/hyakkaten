from decimal import Decimal

from django.core.management.base import BaseCommand

from laptop.models import Laptop


class Command(BaseCommand):
    help = "Seed laptop sample data"

    def handle(self, *args, **options):
        sample_rows = [
            {"name": "Dell XPS 13", "brand": "Dell", "model": "XPS 13 9340", "price": Decimal("32990000"), "stock": 8, "image_url": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45", "specs": {"cpu": "Intel Core Ultra 7", "ram": "16GB", "storage": "512GB SSD"}},
            {"name": "MacBook Air M3", "brand": "Apple", "model": "Air 13 M3", "price": Decimal("31990000"), "stock": 12, "image_url": "https://images.unsplash.com/photo-1517336714739-489689fd1ca8", "specs": {"cpu": "Apple M3", "ram": "16GB", "storage": "512GB SSD"}},
            {"name": "HP Spectre x360", "brand": "HP", "model": "14-eu", "price": Decimal("35990000"), "stock": 4, "image_url": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853", "specs": {"cpu": "Intel Core i7", "ram": "16GB", "storage": "1TB SSD"}},
            {"name": "Lenovo ThinkPad X1", "brand": "Lenovo", "model": "Carbon Gen 12", "price": Decimal("42990000"), "stock": 6, "image_url": "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2", "specs": {"cpu": "Intel Core Ultra 7", "ram": "32GB", "storage": "1TB SSD"}},
            {"name": "Asus Zenbook 14", "brand": "Asus", "model": "UX3405", "price": Decimal("27990000"), "stock": 7, "image_url": "https://images.unsplash.com/photo-1504707748692-419802cf939d", "specs": {"cpu": "Intel Core Ultra 5", "ram": "16GB", "storage": "512GB SSD"}},
            {"name": "Acer Swift Go", "brand": "Acer", "model": "SFG14", "price": Decimal("22990000"), "stock": 3, "image_url": "https://images.unsplash.com/photo-1541807084-5c52b6b3adef", "specs": {"cpu": "Intel Core i5", "ram": "16GB", "storage": "512GB SSD"}},
            {"name": "MSI Prestige 14", "brand": "MSI", "model": "Prestige 14 Evo", "price": Decimal("28990000"), "stock": 0, "image_url": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed", "specs": {"cpu": "Intel Core i7", "ram": "16GB", "storage": "1TB SSD"}},
            {"name": "Razer Blade 14", "brand": "Razer", "model": "Blade 14 2025", "price": Decimal("54990000"), "stock": 2, "image_url": "https://images.unsplash.com/photo-1611186871348-b1ce696e52c9", "specs": {"cpu": "AMD Ryzen 9", "ram": "32GB", "storage": "1TB SSD"}},
        ]
        created = 0
        for row in sample_rows:
            _, is_created = Laptop.objects.get_or_create(brand=row["brand"], model=row["model"], defaults=row)
            if is_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded laptop data. New rows: {created}"))
