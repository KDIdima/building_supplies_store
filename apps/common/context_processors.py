"""Template context shared across the whole project."""

from apps.cart.cart import Cart
from apps.catalog.models import Category



def site_context(request):
    """Expose navigation entities and cart counters to all templates."""
    cart = Cart(request)
    return {
        "site_name": "СтройМаркет",
        "nav_categories": Category.objects.filter(is_active=True)[:8],
        "cart_items_count": len(cart),
    }
