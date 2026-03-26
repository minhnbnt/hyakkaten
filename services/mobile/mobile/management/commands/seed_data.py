from decimal import Decimal

from django.core.management.base import BaseCommand

from mobile.models import Mobile


class Command(BaseCommand):
    help = "Seed mobile sample data"

    def handle(self, *args, **options):
        sample_rows = [
            {"name": "iPhone 16", "brand": "Apple", "model": "A3290", "price": Decimal("26990000"), "stock": 10, "image_url": "https://picsum.photos/seed/iphone16/800/500", "specs": {"display": "6.1 OLED", "ram": "8GB", "storage": "128GB"}},
            {"name": "iPhone 16 Pro", "brand": "Apple", "model": "A3293", "price": Decimal("32990000"), "stock": 7, "image_url": "https://picsum.photos/seed/iphone16pro/800/500", "specs": {"display": "6.3 OLED", "ram": "8GB", "storage": "256GB"}},
            {"name": "Galaxy S25", "brand": "Samsung", "model": "SM-S931", "price": Decimal("22990000"), "stock": 9, "image_url": "https://picsum.photos/seed/galaxys25/800/500", "specs": {"display": "6.2 AMOLED", "ram": "12GB", "storage": "256GB"}},
            {"name": "Galaxy S25 Ultra", "brand": "Samsung", "model": "SM-S938", "price": Decimal("33990000"), "stock": 3, "image_url": "https://picsum.photos/seed/galaxys25ultra/800/500", "specs": {"display": "6.8 AMOLED", "ram": "12GB", "storage": "512GB"}},
            {"name": "Xiaomi 15", "brand": "Xiaomi", "model": "X15", "price": Decimal("16990000"), "stock": 11, "image_url": "https://picsum.photos/seed/xiaomi15/800/500", "specs": {"display": "6.36 AMOLED", "ram": "12GB", "storage": "256GB"}},
            {"name": "Xiaomi 15 Pro", "brand": "Xiaomi", "model": "X15P", "price": Decimal("21990000"), "stock": 5, "image_url": "https://picsum.photos/seed/xiaomi15pro/800/500", "specs": {"display": "6.73 AMOLED", "ram": "16GB", "storage": "512GB"}},
            {"name": "OPPO Find X8", "brand": "OPPO", "model": "CPH2801", "price": Decimal("19990000"), "stock": 2, "image_url": "https://picsum.photos/seed/oppofindx8/800/500", "specs": {"display": "6.7 OLED", "ram": "12GB", "storage": "256GB"}},
            {"name": "vivo X200", "brand": "vivo", "model": "V2401", "price": Decimal("18990000"), "stock": 0, "image_url": "https://picsum.photos/seed/vivox200/800/500", "specs": {"display": "6.78 AMOLED", "ram": "12GB", "storage": "256GB"}},
            {"name": "iPhone 15", "brand": "Apple", "model": "A3090", "price": Decimal("21990000"), "stock": 13, "image_url": "https://picsum.photos/seed/iphone15/800/500", "specs": {"display": "6.1 OLED", "ram": "6GB", "storage": "128GB", "camera": "48MP"}},
            {"name": "Galaxy A56", "brand": "Samsung", "model": "SM-A566", "price": Decimal("10990000"), "stock": 20, "image_url": "https://picsum.photos/seed/galaxya56/800/500", "specs": {"display": "6.6 AMOLED", "ram": "8GB", "storage": "256GB", "battery": "5000mAh"}},
            {"name": "Xiaomi Redmi Note 14", "brand": "Xiaomi", "model": "RN14", "price": Decimal("7990000"), "stock": 18, "image_url": "https://picsum.photos/seed/redminote14/800/500", "specs": {"display": "6.67 AMOLED", "ram": "8GB", "storage": "256GB", "battery": "5100mAh"}},
            {"name": "OPPO Reno 13", "brand": "OPPO", "model": "CPH2808", "price": Decimal("13990000"), "stock": 7, "image_url": "https://picsum.photos/seed/opporeno13/800/500", "specs": {"display": "6.7 OLED", "ram": "12GB", "storage": "256GB", "camera": "50MP"}},
        ]
        created = 0
        for row in sample_rows:
            _, is_created = Mobile.objects.get_or_create(brand=row["brand"], model=row["model"], defaults=row)
            if is_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded mobile data. New rows: {created}"))
