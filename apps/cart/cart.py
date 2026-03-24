from decimal import Decimal

from django.conf import settings

from apps.catalog.models import Product


class Cart:
    """Session-backed shopping cart."""

    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if cart is None:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product: Product, quantity: int = 1, override_quantity: bool = False):
        product_id = str(product.id)
        current_quantity = self.cart.get(product_id, {}).get("quantity", 0)
        target_quantity = quantity if override_quantity else current_quantity + quantity
        target_quantity = max(1, min(target_quantity, product.stock_quantity))

        self.cart[product_id] = {
            "quantity": target_quantity,
            "price": str(product.price),
            "name": product.name,
            "sku": product.sku,
        }
        self.save()

    def save(self):
        self.session.modified = True

    def remove(self, product: Product):
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def clear(self):
        self.session.pop(settings.CART_SESSION_ID, None)
        self.save()

    def __iter__(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids, is_active=True)
        cart_copy = self.cart.copy()
        for product in products:
            cart_copy[str(product.id)]["product"] = product

        for item in cart_copy.values():
            item["price"] = Decimal(item["price"])
            item["total_price"] = item["price"] * item["quantity"]
            yield item

    def __len__(self):
        return sum(item["quantity"] for item in self.cart.values())

    def get_total_price(self):
        return sum(Decimal(item["price"]) * item["quantity"] for item in self.cart.values())
