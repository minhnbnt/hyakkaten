from decimal import Decimal

from django.core.management.base import BaseCommand

from clothes.models import Clothes


class Command(BaseCommand):
    help = "Seed clothes sample data"

    def handle(self, *args, **options):
        sample_rows = [
            {
                "name": "Classic Oxford Shirt",
                "brand": "Uniqlo",
                "size": "M",
                "color": "White",
                "price": Decimal("690000"),
                "material": "Cotton",
                "stock": 24,
                "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab",
            },
            {
                "name": "Relaxed Linen Shirt",
                "brand": "Muji",
                "size": "L",
                "color": "Beige",
                "price": Decimal("890000"),
                "material": "Linen",
                "stock": 16,
                "image_url": "https://images.unsplash.com/photo-1483985988355-763728e1935b",
            },
            {
                "name": "Straight Fit Jeans",
                "brand": "Levi's",
                "size": "32",
                "color": "Indigo",
                "price": Decimal("1290000"),
                "material": "Denim",
                "stock": 13,
                "image_url": "https://images.unsplash.com/photo-1542272604-787c3835535d",
            },
            {
                "name": "Pleated Trousers",
                "brand": "Zara",
                "size": "30",
                "color": "Charcoal",
                "price": Decimal("1190000"),
                "material": "Wool Blend",
                "stock": 11,
                "image_url": "https://images.unsplash.com/photo-1473966968600-fa801b869a1a",
            },
            {
                "name": "Crew Neck Tee",
                "brand": "H&M",
                "size": "M",
                "color": "Black",
                "price": Decimal("390000"),
                "material": "Cotton",
                "stock": 40,
                "image_url": "https://images.unsplash.com/photo-1523381210434-271e8be1f52b",
            },
            {
                "name": "Oversized Hoodie",
                "brand": "Nike",
                "size": "L",
                "color": "Gray",
                "price": Decimal("1490000"),
                "material": "Fleece",
                "stock": 9,
                "image_url": "https://images.unsplash.com/photo-1512436991641-6745cdb1723f",
            },
            {
                "name": "Lightweight Jacket",
                "brand": "The North Face",
                "size": "XL",
                "color": "Navy",
                "price": Decimal("2190000"),
                "material": "Polyester",
                "stock": 7,
                "image_url": "https://images.unsplash.com/photo-1548883354-7622d03aca27",
            },
            {
                "name": "Summer Dress",
                "brand": "Mango",
                "size": "S",
                "color": "Pink",
                "price": Decimal("990000"),
                "material": "Viscose",
                "stock": 14,
                "image_url": "https://images.unsplash.com/photo-1496747611176-843222e1e57c",
            },
            {
                "name": "Minimal Blazer",
                "brand": "COS",
                "size": "M",
                "color": "Olive",
                "price": Decimal("2490000"),
                "material": "Wool Blend",
                "stock": 6,
                "image_url": "https://images.unsplash.com/photo-1591047139829-d91aecb6caea",
            },
            {
                "name": "Pleated Midi Skirt",
                "brand": "Zara",
                "size": "M",
                "color": "Cream",
                "price": Decimal("1090000"),
                "material": "Polyester",
                "stock": 12,
                "image_url": "https://images.unsplash.com/photo-1583496661160-fb5886a13d73",
            },
            {
                "name": "Knit Cardigan",
                "brand": "Uniqlo",
                "size": "L",
                "color": "Brown",
                "price": Decimal("1290000"),
                "material": "Cotton Knit",
                "stock": 15,
                "image_url": "https://images.unsplash.com/photo-1434389677669-e08b4cac3105",
            },
            {
                "name": "Wide Leg Pants",
                "brand": "Massimo Dutti",
                "size": "32",
                "color": "Stone",
                "price": Decimal("1790000"),
                "material": "Linen Blend",
                "stock": 10,
                "image_url": "https://images.unsplash.com/photo-1475180098004-ca77a66827be",
            },
            {
                "name": "Denim Jacket",
                "brand": "Levi's",
                "size": "L",
                "color": "Blue",
                "price": Decimal("1990000"),
                "material": "Denim",
                "stock": 8,
                "image_url": "https://images.unsplash.com/photo-1503341504253-dff4815485f1",
            },
            {
                "name": "Athletic Joggers",
                "brand": "Adidas",
                "size": "M",
                "color": "Black",
                "price": Decimal("890000"),
                "material": "Polyester",
                "stock": 18,
                "image_url": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f",
            },
        ]

        created = 0
        for row in sample_rows:
            _, is_created = Clothes.objects.get_or_create(
                brand=row["brand"],
                name=row["name"],
                size=row["size"],
                color=row["color"],
                defaults=row,
            )
            if is_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded clothes data. New rows: {created}"))
