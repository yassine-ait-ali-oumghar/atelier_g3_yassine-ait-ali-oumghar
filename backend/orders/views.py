from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Order, OrderItem
from .forms import OrderForm
from cart.utils import get_cart


class CreateOrderView(LoginRequiredMixin, View):
    login_url = '/users/login/'

    def get(self, request):
        form = OrderForm()
        cart = get_cart(request)
        return render(request, 'orders/shipping.html', {'form': form, 'cart': cart})

    def post(self, request):
        form = OrderForm(request.POST)
        cart = get_cart(request)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()
            # Create order items from cart
            for item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    unit_price=item.product.price
                )
            order.calculate_total()
            # Clear cart
            cart.items.all().delete()
            return redirect('order_confirmation', pk=order.id)
        return render(request, 'orders/shipping.html', {'form': form, 'cart': cart})


class OrderConfirmationView(LoginRequiredMixin, View):
    login_url = '/users/login/'

    def get(self, request, pk):
        from django.shortcuts import get_object_or_404
        order = get_object_or_404(Order, pk=pk, user=request.user)
        return render(request, 'orders/confirmation.html', {'order': order})
