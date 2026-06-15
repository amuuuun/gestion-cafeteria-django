from django.core.management.base import BaseCommand
from menu.models import Category, Product


class Command(BaseCommand):
    help = 'Créer les catégories et produits exemples pour la cafétéria'

    def handle(self, *args, **kwargs):
        categories = [
            ('Boissons', 'Cafés, jus, eau et boissons'),
            ('Snacks', 'Sandwichs, biscuits et produits rapides'),
            ('Plats', 'Plats principaux de la cafétéria'),
            ('Desserts', 'Desserts et sucreries'),
        ]

        category_objects = {}
        for name, description in categories:
            category, _ = Category.objects.get_or_create(
                name=name,
                defaults={'description': description}
            )
            category_objects[name] = category

        products = [
            ('Café noir', 'Boissons', 8, 30, 5),
            ('Jus orange', 'Boissons', 12, 20, 5),
            ('Eau minérale', 'Boissons', 5, 4, 5),
            ('Sandwich poulet', 'Snacks', 18, 12, 5),
            ('Chips', 'Snacks', 7, 18, 5),
            ('Tajine poulet', 'Plats', 35, 8, 5),
            ('Pâtes bolognaise', 'Plats', 30, 10, 5),
            ('Cheesecake', 'Desserts', 20, 3, 5),
            ('Muffin chocolat', 'Desserts', 10, 15, 5),
        ]

        for name, category_name, price, stock, low_stock_limit in products:
            Product.objects.get_or_create(
                name=name,
                defaults={
                    'category': category_objects[category_name],
                    'price': price,
                    'stock': stock,
                    'low_stock_limit': low_stock_limit,
                    'is_available': True,
                }
            )

        self.stdout.write(self.style.SUCCESS('Catégories et produits exemples créés avec succès.'))
