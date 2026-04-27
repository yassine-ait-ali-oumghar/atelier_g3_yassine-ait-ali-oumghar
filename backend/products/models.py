from django.db import models

# Atelier 3 - Modeles Category et Product
class Category(models.Model):
    name = models.CharField(max_length=250, unique=True, verbose_name="Nom")
    slug = models.SlugField(max_length=250, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"


class Product(models.Model):
    name = models.CharField(max_length=250, verbose_name="Nom")
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix")
    stock = models.PositiveIntegerField(default=0, verbose_name="Quantité en stock")
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='products',
        verbose_name="catégorie"
    )
    # Atelier 3 - champ image ajoute apres Pillow
    image = models.ImageField(null=True, upload_to='products/', blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
