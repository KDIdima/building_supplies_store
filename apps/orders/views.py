from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.views.generic import DetailView, FormView, ListView

from apps.cart.cart import Cart

from .forms import OrderCreateForm
from .models import Order


class CheckoutView(LoginRequiredMixin, FormView):
    template_name = "orders/checkout.html"
    form_class = OrderCreateForm

    def dispatch(self, request, *args, **kwargs):
        self.cart = Cart(request)
        if len(self.cart) == 0:
            messages.warning(request, "Корзина пуста.")
            return redirect("catalog:product_list")
        return super().dispatch(request, *args, **kwargs)

    def get_initial(self):
        initial = super().get_initial()
        user = self.request.user
        initial.update(
            {
                "customer_name": user.get_full_name() or user.username,
                "email": user.email,
                "phone": getattr(user.profile, "phone", ""),
                "delivery_address": getattr(user.profile, "address", ""),
            }
        )
        return initial

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["cart"] = self.cart
        return context

    def form_valid(self, form):
        try:
            order = Order.create_from_cart(user=self.request.user, cart=self.cart, cleaned_data=form.cleaned_data)
        except ValueError as exc:
            form.add_error(None, str(exc))
            return self.form_invalid(form)

        self.cart.clear()
        messages.success(self.request, f"Заказ #{order.pk} успешно оформлен.")
        return redirect("orders:detail", pk=order.pk)


class OrderHistoryView(LoginRequiredMixin, ListView):
    model = Order
    template_name = "orders/history.html"
    context_object_name = "orders"
    paginate_by = 10

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related("items").order_by("-created_at")


class OrderDetailView(LoginRequiredMixin, DetailView):
    model = Order
    template_name = "orders/detail.html"
    context_object_name = "order"

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related("items__product")
