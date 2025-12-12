from django.urls import path
from .views import *
urlpatterns = [
    path('', shop_view, name='shop'),
    path("product/<product_id>", product_view, name="product"),
    path('paymemnt_successful/', payment_successful, name='payment_successful'),
    path('payment_cancelled/', payment_cancelled, name='payment_cancelled'),
    path('webhook/', stripe_webhook, name='stripe_webhook'),
    path('add_to_cart/<product_id>', add_to_cart, name='add_to_cart'),
    path('cart/', cart_view, name='cart')
]

