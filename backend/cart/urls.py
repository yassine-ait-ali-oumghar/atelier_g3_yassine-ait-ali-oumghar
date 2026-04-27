from django.urls import path
from .views import AddToCartView, CartDetailView, CartItemDeleteView, CartItemUpdateView

urlpatterns = [
    path('add/<int:product_id>', AddToCartView.as_view(), name='add_cart'),
    path('', CartDetailView.as_view(), name='cart_detail'),
    path('delete/<int:pk>', CartItemDeleteView.as_view(), name='cartitem_delete'),
    path('update/<int:pk>', CartItemUpdateView.as_view(), name='cartitem_update'),
]
