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
            {"name": "Dell Inspiron 15", "brand": "Dell", "model": "Inspiron 15 3530", "price": Decimal("17990000"), "stock": 15, "image_url": "https://images.unsplash.com/photo-1484788984921-03950022c9ef", "specs": {"cpu": "Intel Core i5", "ram": "16GB", "storage": "512GB SSD", "display": "15.6 FHD"}},
            {"name": "MacBook Pro 14", "brand": "Apple", "model": "M4 Pro 14", "price": Decimal("49990000"), "stock": 5, "image_url": "https://images.unsplash.com/photo-1498050108023-c5249f4df085", "specs": {"cpu": "Apple M4 Pro", "ram": "24GB", "storage": "1TB SSD", "display": "Liquid Retina XDR"}},
            {"name": "HP Pavilion 14", "brand": "HP", "model": "Pavilion 14-dv", "price": Decimal("19990000"), "stock": 9, "image_url": "https://images.unsplash.com/photo-1595327656903-2f54e37ce09b", "specs": {"cpu": "Intel Core i5", "ram": "8GB", "storage": "512GB SSD", "display": "14 FHD"}},
            {"name": "Lenovo IdeaPad Slim 5", "brand": "Lenovo", "model": "IdeaPad Slim 5 14", "price": Decimal("20990000"), "stock": 11, "image_url": "https://images.unsplash.com/photo-1516387938699-a93567ec168e", "specs": {"cpu": "AMD Ryzen 7", "ram": "16GB", "storage": "512GB SSD", "display": "14 2.2K"}},
        ]
        created = 0
        for row in sample_rows:
            _, is_created = Laptop.objects.get_or_create(brand=row["brand"], model=row["model"], defaults=row)
            if is_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded laptop data. New rows: {created}"))
