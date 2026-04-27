from django.db import models
from django.conf import settings
from products.models import Product

# Atelier 3 - Diagramme de classe : Order et OrderItem
class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('confirmed', 'Confirmée'),
        ('shipped', 'Expédiée'),
        ('delivered', 'Livrée'),
        ('cancelled', 'Annulée'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='orders',
        verbose_name="Utilisateur"
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Statut")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    shipping_address = models.TextField(verbose_name="Adresse de livraison", blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Total")

    def __str__(self):
        return f"Commande #{self.id} - {self.user.username}"

    def calculate_total(self):
        self.total_price = sum(item.subtotal() for item in self.items.all())
        self.save()

    class Meta:
        verbose_name = "Commande"
        verbose_name_plural = "Commandes"
        ordering = ['-created_at']


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, verbose_name="Produit")
    quantity = models.PositiveIntegerField(default=1, verbose_name="Quantité")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix unitaire")

    def __str__(self):
        return f"{self.quantity} x {self.product.name if self.product else 'Produit supprimé'}"

    def subtotal(self):
        return self.unit_price * self.quantity

    class Meta:
        verbose_name = "Article de commande"
        verbose_name_plural = "Articles de commande"
