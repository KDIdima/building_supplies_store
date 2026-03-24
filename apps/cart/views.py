from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View

from apps.catalog.models import Product

from .cart import Cart
from .forms import CartAddProductForm


class CartDetailView(View):
    template_name = "cart/detail.html"

    def get(self, request):
        cart = Cart(request)
        update_forms = {
            item["product"].id: CartAddProductForm(initial={"quantity": item["quantity"], "override": True})
            for item in cart
        }
        return render(request, self.template_name, {"cart": cart, "update_forms": update_forms})


class CartAddView(View):
    def post(self, request, product_id):
        cart = Cart(request)
        product = get_object_or_404(Product, id=product_id, is_active=True)
        form = CartAddProductForm(request.POST)
        if form.is_valid():
            quantity = form.cleaned_data["quantity"]
            if quantity > product.stock_quantity:
                messages.error(request, "Нельзя добавить больше товара, чем есть на складе.")
            else:
                cart.add(product=product, quantity=quantity, override_quantity=form.cleaned_data["override"])
                messages.success(request, "Товар добавлен в корзину.")
        return redirect("cart:detail")


class CartRemoveView(View):
    def post(self, request, product_id):
        cart = Cart(request)
        product = get_object_or_404(Product, id=product_id, is_active=True)
        cart.remove(product)
        messages.info(request, "Товар удален из корзины.")
        return redirect("cart:detail")
