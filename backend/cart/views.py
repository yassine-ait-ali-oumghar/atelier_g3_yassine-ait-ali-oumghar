from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.views.generic import DetailView, DeleteView, UpdateView
from django.urls import reverse_lazy
from .models import CartItem, Cart
from products.models import Product


class AddToCartView(View):

    def post(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        try:
            quantity = int(request.POST.get('quantity'))
            if quantity < 1:
                quantity = 1
        except ValueError:
            quantity = 1

        if quantity > product.stock:
            return redirect(f'/products/product/{product.id}?error=Quantité demandée supérieure au stock disponible')

        if request.user.is_authenticated:
            cart, _ = Cart.objects.get_or_create(user=request.user)
        else:
            if not request.session.session_key:
                request.session.create()
            session_key = request.session.session_key
            cart, _ = Cart.objects.get_or_create(session_key=session_key)

        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if created:
            cart_item.quantity = quantity
        else:
            # Vérification supplémentaire pour le cumul
            if cart_item.quantity + quantity > product.stock:
                return redirect(f'/products/product/{product.id}?error=Total en panier supérieur au stock')
            cart_item.quantity += quantity
        
        cart_item.save()
        return redirect('cart_detail')


class CartDetailView(DetailView):
    model = Cart
    template_name = 'cart/detail_cart.html'
    context_object_name = 'cart'

    def get_object(self):
        if self.request.user.is_authenticated:
            # Récupère ou crée le panier de l'utilisateur connecté
            cart, created = Cart.objects.get_or_create(user=self.request.user)
        else:
            if not self.request.session.session_key:
                self.request.session.create()
            session_key = self.request.session.session_key
            cart, created = Cart.objects.get_or_create(session_key=session_key)
        return cart


class CartItemDeleteView(DeleteView):
    model = CartItem
    template_name = 'cart/cartitem_delete.html'
    success_url = reverse_lazy('cart_detail')


class CartItemUpdateView(View):
    def post(self, request, pk):
        cart_item = get_object_or_404(CartItem, pk=pk)
        try:
            quantity = int(request.POST.get('quantity', 1))
            if quantity < 1:
                quantity = 1
        except ValueError:
            quantity = 1
        cart_item.quantity = quantity
        cart_item.save()
        return redirect('cart_detail')
