import os
import django

# Configuration de l'environnement Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product, Category
from django.core.files import File

def populate():
    # Création des catégories
    categories_data = [
        {'name': 'Scelleurs sous vide', 'slug': 'scelleurs-sous-vide'},
        {'name': 'Précision Cooker', 'slug': 'precision-cooker'},
        {'name': 'Accessoires', 'slug': 'accessoires'},
    ]

    categories = {}
    for cat_data in categories_data:
        cat, created = Category.objects.get_or_create(name=cat_data['name'], defaults={'slug': cat_data['slug']})
        categories[cat_data['name']] = cat
        if created:
            print(f"Catégorie créée : {cat.name}")

    # Données des produits
    products_data = [
        {
            'name': 'Machine à emballer sous vide Pro',
            'description': 'Scelleur sous vide professionnel haute performance pour toutes vos préparations.',
            'price': 966.99,
            'stock': 10,
            'category': 'Scelleurs sous vide',
            'image_path': 'machine-sous-vide.png'
        },
        {
            'name': 'Mini cuiseur de précision',
            'description': 'Cuiseur immersible compact pour une cuisson sous-vide parfaite au degré près.',
            'price': 2999.99,
            'stock': 7,
            'category': 'Précision Cooker',
            'image_path': 'cuiseur-precision.png'
        },
        {
            'name': 'Récipient isotherme pour cuiseur',
            'description': 'Bac isotherme conçu pour maintenir la température stable lors de longues cuissons.',
            'price': 1490.89,
            'stock': 5,
            'category': 'Accessoires',
            'image_path': 'recipient-isotherme.png'
        },
        {
            'name': 'Poêle en fonte',
            'description': 'Poêle en fonte robuste, idéale pour saisir vos viandes après cuisson sous-vide.',
            'price': 399.99,
            'stock': 11,
            'category': 'Accessoires',
            'image_path': 'poele-fonte.png'
        },
    ]

    # Création des produits
    for p_data in products_data:
        product, created = Product.objects.get_or_create(
            name=p_data['name'],
            defaults={
                'description': p_data['description'],
                'price': p_data['price'],
                'stock': p_data['stock'],
                'category': categories[p_data['category']]
            }
        )
        
        if created:
            # On assigne l'image si elle existe
            full_image_path = os.path.join('media', 'products', p_data['image_path'])
            if os.path.exists(full_image_path):
                with open(full_image_path, 'rb') as f:
                    product.image.save(p_data['image_path'], File(f), save=True)
            print(f"Produit créé : {product.name}")
        else:
            print(f"Produit déjà existant : {product.name}")

if __name__ == '__main__':
    print("Début du peuplement de la base de données...")
    populate()
    print("Fin du peuplement !")
