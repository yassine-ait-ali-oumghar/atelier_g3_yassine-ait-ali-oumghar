from django.core.management.base import BaseCommand
from faker import Faker
import random
from products.models import Category, Product

fake = Faker('fr_FR')

CATEGORIES = [
    'Scelleurs sous vide',
    'Accessoires',
    'Précision Cooker',
    'Couteaux',
    'Ustensiles',
    'Electroménager',
]

class Command(BaseCommand):
    help = 'Genere de fausses donnees pour les produits'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=20, help='Nombre de produits a creer')

    def handle(self, *args, **options):
        count = options['count']
        self.stdout.write('Création des catégories...')

        categories = []
        for cat_name in CATEGORIES:
            cat, created = Category.objects.get_or_create(
                name=cat_name,
                defaults={'slug': cat_name.lower().replace(' ', '-')}
            )
            categories.append(cat)
            if created:
                self.stdout.write(f'  Catégorie créée : {cat_name}')

        self.stdout.write(f'Création de {count} produits...')
        for i in range(count):
            product = Product.objects.create(
                name=fake.catch_phrase(),
                description=fake.paragraph(nb_sentences=3),
                price=round(random.uniform(5.99, 499.99), 2),
                stock=random.randint(0, 50),
                category=random.choice(categories),
            )
        self.stdout.write(self.style.SUCCESS(f'✓ {count} produits créés avec succès !'))
